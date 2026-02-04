# -*- coding: utf-8 -*-


# cross_section_plot.py
import os
import numpy as np
import tkinter as tk
from tkinter import filedialog, messagebox

import matplotlib
matplotlib.use("TkAgg")

from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import (
    FigureCanvasTkAgg,
    NavigationToolbar2Tk,
)

# =================================================
# Data utilities
# =================================================
def read_xs_file(path: str):
    """
    Read cross-section file:
    - comment lines start with '#'
    - numeric columns: Energy(eV), Sigma(b)
    Returns sorted arrays: E_eV, sigma_b
    """
    E, S = [], []

    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue

            parts = line.split()
            if len(parts) < 2:
                continue

            try:
                E.append(float(parts[0]))
                S.append(float(parts[1]))
            except ValueError:
                continue

    if not E:
        raise ValueError("no numeric data")

    E = np.asarray(E, dtype=float)
    S = np.asarray(S, dtype=float)

    idx = np.argsort(E)
    return E[idx], S[idx]


def decide_xscale_by_pointcount(datasets, x_max=30.0, n_threshold=1000):
    """
    If ANY dataset has more than n_threshold points within 0..x_max MeV,
    use log x; otherwise linear x.
    """
    for E, _, _ in datasets:
        xmask = (E >= 0) & (E <= x_max)
        if np.count_nonzero(xmask) > n_threshold:
            return "log"
    return "linear"


def decide_yscale_by_dynamicrange(datasets, x_max=30.0, ratio_threshold=1e3):
    """
    If max(sigma)/min(sigma>0) within 0..x_max MeV >= ratio_threshold,
    use log y; otherwise linear y.
    """
    mins, maxs = [], []

    for E, S, _ in datasets:
        xmask = (E >= 0) & (E <= x_max)
        Sx = S[xmask]
        Spos = Sx[Sx > 0]
        if Spos.size == 0:
            continue
        mins.append(np.min(Spos))
        maxs.append(np.max(Spos))

    if not mins:
        return "linear"

    global_min = min(mins)
    global_max = max(maxs)

    if global_min <= 0:
        return "log"

    ratio = global_max / global_min
    return "log" if ratio >= ratio_threshold else "linear"


# =================================================
# GUI tab (embeddable)
# =================================================
class CrossSectionPlotTab(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent)

        self.current_folder = None

        # ---- Matplotlib figure ----
        self.figure = Figure(figsize=(8, 5), dpi=100)
        self.ax = self.figure.add_subplot(111)

        # ---- Top controls ----
        top = tk.Frame(self)
        top.pack(side=tk.TOP, fill=tk.X, padx=10, pady=10)

        self.btn_pick = tk.Button(top, text="Select folder", command=self.pick_folder)
        self.btn_pick.pack(side=tk.LEFT)

        self.folder_label = tk.Label(top, text="No folder selected.", anchor="w")
        self.folder_label.pack(side=tk.LEFT, padx=10, fill=tk.X, expand=True)

        # ---- Plot area ----
        plot_frame = tk.Frame(self)
        plot_frame.pack(side=tk.TOP, fill=tk.BOTH, expand=True, padx=10)

        self.canvas = FigureCanvasTkAgg(self.figure, master=plot_frame)
        self.canvas.draw()
        self.canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)

        self.toolbar = NavigationToolbar2Tk(self.canvas, plot_frame)
        self.toolbar.update()
        self.toolbar.pack(fill=tk.X)

        # ---- Bottom controls ----
        bottom = tk.Frame(self)
        bottom.pack(side=tk.TOP, fill=tk.X, padx=10, pady=10)

        self.btn_save = tk.Button(
            bottom, text="Save image", command=self.save_figure, state=tk.DISABLED
        )
        self.btn_save.pack(side=tk.LEFT)

        self.status = tk.Label(bottom, text="", anchor="w")
        self.status.pack(side=tk.LEFT, padx=10, fill=tk.X, expand=True)

    # -------------------------------------------------
    # helpers
    # -------------------------------------------------
    def set_status(self, text: str):
        self.status.config(text=text)
        self.update_idletasks()

    # -------------------------------------------------
    # callbacks
    # -------------------------------------------------
    def pick_folder(self):
        folder = filedialog.askdirectory(title="Select the reaction cross-section data folder")
        if not folder:
            return

        self.current_folder = folder
        self.folder_label.config(text=folder)
        self.set_status("Loading data...")

        try:
            self.plot_from_folder(folder)
            self.btn_save.config(state=tk.NORMAL)
            self.set_status("Done.")
        except Exception as e:
            self.btn_save.config(state=tk.DISABLED)
            self.set_status("An error occurred.")
            messagebox.showerror("Error", str(e))

    def plot_from_folder(self, folder: str):
        files = sorted(
            os.path.join(folder, f)
            for f in os.listdir(folder)
            if f.lower().endswith(".txt")
        )
        if not files:
            raise RuntimeError("No .txt files found in the folder.")

        datasets = []
        skipped = []

        for path in files:
            try:
                E_eV, sigma_b = read_xs_file(path)
                E_MeV = E_eV / 1e6
                datasets.append((E_MeV, sigma_b, os.path.basename(path)))
            except Exception as e:
                skipped.append(f"{os.path.basename(path)} ({e})")

        if not datasets:
            raise RuntimeError("No data available.")

        xscale = decide_xscale_by_pointcount(datasets, x_max=30.0, n_threshold=1000)
        yscale = decide_yscale_by_dynamicrange(datasets, x_max=30.0, ratio_threshold=1e3)

        self.ax.clear()

        plotted = 0
        for E, S, label in datasets:
            if xscale == "log":
                xmask = (E > 0) & (E <= 30.0)
            else:
                xmask = (E >= 0) & (E <= 30.0)

            E2 = E[xmask]
            S2 = S[xmask]

            if yscale == "log":
                m = S2 > 0
                E2 = E2[m]
                S2 = S2[m]

            if E2.size < 2:
                continue

            self.ax.plot(E2, S2, label=label)
            plotted += 1

        if plotted == 0:
            raise RuntimeError("No curves to plot.")

        self.ax.set_xlabel("Energy (MeV)")
        self.ax.set_ylabel("Cross section (barns)")
        self.ax.set_title("Reaction Cross Sections")

        if xscale == "log":
            self.ax.set_xscale("log")
            self.ax.set_xlim(1e-11, 30)
        else:
            self.ax.set_xlim(0, 30)

        if yscale == "log":
            self.ax.set_yscale("log")

        if xscale == "log" or yscale == "log":
            self.ax.grid(True, which="both", linestyle="--", linewidth=0.5)
        else:
            self.ax.grid(True, linestyle="--", linewidth=0.5)

        self.ax.legend(fontsize=8)

        self.figure.tight_layout()
        self.canvas.draw()

        msg = f"x={xscale} (N>1000→log), y={yscale} (range≥1e3→log)"
        if skipped:
            msg += f" | Skipped {len(skipped)} files"
        self.set_status(msg)

    def save_figure(self):
        if not self.current_folder:
            return

        file_path = filedialog.asksaveasfilename(
            title="Save image",
            defaultextension=".png",
            filetypes=[
                ("PNG", "*.png"),
                ("JPG", "*.jpg"),
                ("PDF", "*.pdf"),
                ("SVG", "*.svg"),
                ("All files", "*.*"),
            ],
        )
        if not file_path:
            return

        try:
            self.figure.savefig(file_path, dpi=300, bbox_inches="tight")
            self.set_status(f"Saved:{file_path}")
        except Exception as e:
            messagebox.showerror("Save failed.", str(e))


# =================================================
# Standalone entry (for testing)
# =================================================
if __name__ == "__main__":
    root = tk.Tk()
    root.title("Reaction Cross Sections Plotter")
    tab = CrossSectionPlotTab(root)
    tab.pack(fill="both", expand=True)
    root.mainloop()
