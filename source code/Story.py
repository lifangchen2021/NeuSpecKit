# -*- coding: utf-8 -*-
"""
Created on Tue Dec 16 10:39:11 2025

@author: user
"""

#%%

import tkinter as tk
import base64
from io import BytesIO
from tkinter import ttk
from PIL import Image, ImageTk
from pathlib import Path
from tkinter import messagebox, filedialog, simpledialog

from neutron_station import neutron_station
from cross_sections import cross_sections
from Target_Station_Experimental_Design import Target_Station_Experimental_Design
from prior_spectrum import prior_spectrum

"""Read the converted image and files"""
byte_data = base64.b64decode(neutron_station)
image_data = BytesIO(byte_data)


class InfoPopup(tk.Toplevel):
    """Scrollable text window"""
    def __init__(self, master, title, text):
        top = master.winfo_toplevel()
        super().__init__(top)
        self.title(title)
        self.geometry("400x500")
        self.transient(top)
        self.grab_set()       

        frame = ttk.Frame(self, padding=10)
        frame.pack(fill="both", expand=True)

        scrollbar = ttk.Scrollbar(frame)
        scrollbar.pack(side="right", fill="y")

        txt = tk.Text(frame, wrap="word", yscrollcommand=scrollbar.set)
        txt.pack(side="left", fill="both", expand=True)
        scrollbar.config(command=txt.yview)

        txt.insert("1.0", text)
        txt.config(state="disabled")  

        # --- Add a bottom “Confirm” button ---
        btns = ttk.Frame(self, padding=(0, 10, 0, 0))
        btns.pack(fill="x")

        ok_btn = ttk.Button(btns, text="確定", command=self.destroy)
        ok_btn.pack(side="right")

        # Enable closing with Enter / Esc
        self.bind("<Return>", lambda e: self.destroy())
        self.bind("<Escape>", lambda e: self.destroy())

        # Focus the button so users can press Enter immediately
        ok_btn.focus_set()


class StoryTab(tk.Frame):
    """
    A tab Frame compatible with ttk.Notebook
    """
    def __init__(self, parent):
        super().__init__(parent)

        # --- 讀取原始圖片 ---
        self.img_original = Image.open(image_data)
        self.orig_w, self.orig_h = self.img_original.size

        # 初始縮放比例（1.0=不縮放）
        self.scale = 1.0
        self.photo = None

        # --- UI：Canvas + 狀態列 ---
        self.canvas = tk.Canvas(self, highlightthickness=0)
        self.canvas.pack(fill="both", expand=True)

        self.status = ttk.Label(self, text="x=?, y=?", anchor="w")
        self.status.pack(fill="x")

        # 熱區：用「原始圖片座標」定義（縮放後會自動對應）
        self.hotspots = [
            {"rect": (887, 373, 943, 439), "title": "Neutron target station", "text": """Neutron Target Station

Neutrons are produced by bombarding beryllium with protons.
Neutron activation material placement area, used to measure the neutron energy spectrum and flux.
Materials: Au-197, Fe-56, Al-27, Ni-58, Fe-54, Cu-63, Ti-48, Na-23, Co-59, S-32
Irradiation time: 6 hours
Cooling time: 6 hours
"""},

            {"rect": (349, 184, 415, 214), "title": "Sample stage", "text": """Neutron Diffractometer Sample Stage

Monochromator crystal plane spacing d = 3.35 Å
Incident neutron Bragg angle of the monochromator: 14.25 degrees; monochromator take-off angle: 28.5 degrees

(1) What is the neutron wavelength at the sample stage?
(2) Which activation material would you choose for the measurement?
(3) Which method would you use to analyze the data? Why?
"""},

            {"rect": (1118, 392, 1150, 445), "title": "Neutron Target Station — Instrument Scientist","quiz": {
                "question": "What is the basic definition of the activity (Bq) of a radioactive substance?",
                "options": [
                    "Radioactive material undergoing one decay per second",
                    "One decay per second per unit mass (g) of a radioactive material",
                    "One decay per second per unit mass (kg) of a radioactive material"
                ],
                "answer": 0,  # 0-based
                "wrong_msg": "Would you like to think about it again?"
            }, "text": """The design of the neutron shutter must be coordinated with the beam guide and the neutron spectrum… the choice of materials must also be considered…
What? Are you asking for neutron spectrum data?
I’m busy right now! I’ll give you the experimental data sheets first.
Go to the target station to obtain the activation experiment materials.
Then go to the radiochemical analysis laboratory and ask someone to help measure the activity.
Put the activity data together with the subsequent software calculation results into the tables and the experimental data folder I gave you.
""", "export_zip_3": True},

            {"rect": (234, 698, 284, 760), "title": "Neutron Radiography Experimental Station", "text": """The dark-field images have been completed… next…
The neutron radiography setup is still being prepared.
Imaging requires prior application.
Please come back later.
"""},

            {"rect": (504, 650, 597, 703), "title": "Computational Simulation Experimental Station","quiz": {
                "question": "For a system with n unknowns, if the number of equations involving those unknowns is less than n, what are the characteristics of its solutions?",
                "options": [
                    "No solution",
                    "Infinitely many solutions",
                    "Exactly one solution"
                ],
                "answer": 1,  # 0-based
                "wrong_msg": "Would you like to think about it again?"
            }, "text": """The collimator needs to be tested with a few more parameter sets in McStas…
What? You need MCNP?
That’s restricted software, I can’t provide it to you…
You only need the simulation results? What’s the purpose…?
Alright, if it’s for fitting the experimental results, this data should be sufficient.
""", "export_zip_2": True},

            {"rect": (515, 102, 569, 163), "title": "Neutron Diffraction Experimental Station","quiz": {
                "question": "Which of the following best matches the definition of the half-life of a radioactive nuclide?",
                "options": [
                    "The time required for the parent nuclide to be completely transformed into the daughter nuclide.",
                    "The time required for the number of parent nuclei to decrease to half of its original value.",
                    "The time required for a nuclide in a biological system to be reduced to half of its original amount due to metabolism, excretion, and related processes."
                ],
                "answer": 1,  # 0-based
                "wrong_msg": "Would you like to think about it again?"
            }, "text": """The cooling conditions required for the experimental samples… are currently being scheduled…
The experiment is still in preparation,
but I need someone to help measure the neutron wavelength and flux at the sample stage.
Could you help with that?
Please go to the sample stage to obtain the relevant information. Thank you!
"""},

            {"rect": (96, 91, 154, 145), "title": "Database and Network Control Center","quiz": {
                "question": "Neutrons can undergo various nuclear reactions with atomic nuclei. Some reactions have threshold energies, while others do not. Which of the following reactions has no threshold energy?",
                "options": [
                    "(n,a) reaction",
                    "(n,p) reaction",
                    "(n,r) reaction"
                ],
                "answer": 2,  # 0-based
                "wrong_msg": "Would you like to think about it again?"
            }, "text": """Do you need data from the IAEA…
The website is here: https://www-nds.iaea.org/exfor/endf.htm

You’re going to perform neutron activation spectrum unfolding?
That’s fantastic!
But the database contains a lot of data,
so make sure you select the correct nuclear reactions and database identifiers.

By the way, you’re a rigorous and hardworking young person.
Seeing you reminds me of my younger self.
So I’ll give you a simplified package of commonly used resources.
Good luck!
""", "export_zip_1": True},

            {"rect": (117, 200, 185, 259), "title": "Radiological Laboratory",
             "quiz": {
                 "question": "Which physical formula is the mathematical form of neutron activation similar to?",
                 "options": [
                     "Capacitor charging and discharging. Q = CV(1-exp(-t1/RC)exp(-t2/RC)",
                     "Newton’s second law. F = ma",
                     "Mass–energy equivalence. E = mC^2"
                 ],
                 "answer": 0,  # 0-based
                 "wrong_msg": "Would you like to think about it again?"
             },
             "text": """Are you going to perform nuclide analysis?
That will take some time…
Alright, here is your sample activity data.
Materials and measured activities:
Au-197(1g)：31117.43 Bq
Fe-56(1g) ：13.69 Bq
Al-27(1g) ：32.59 Bq
Ni-58(5g) ：20.10 Bq
Fe-54(5g) ：3.93 Bq
Cu-63(50g)：0.14 Bq
Ti-48(50g)：158.34 Bq
Na-23(1g) ：712.27 Bq
Co-59(1g) ：10.36 Bq
S-23(1q)  ：21.86 Bq
"""}
        ]

        # 事件
        self.canvas.bind("<Button-1>", self.on_click)
        self.canvas.bind("<Motion>", self.on_move)
        self.bind("<Configure>", self.on_resize)

        # 先畫一次（用 after 讓 widget 尺寸初始化後再畫，避免一開始 1x1）
        self.after(50, self.redraw)

    def redraw(self):
        """Scale the image according to the current window size and redraw it."""
        self.canvas.delete("all")

        cw = max(1, self.canvas.winfo_width())
        ch = max(1, self.canvas.winfo_height())

        sx = cw / self.orig_w
        sy = ch / self.orig_h
        self.scale = min(sx, sy)

        new_w = max(1, int(self.orig_w * self.scale))
        new_h = max(1, int(self.orig_h * self.scale))
        img_resized = self.img_original.resize((new_w, new_h), Image.LANCZOS)
        self.photo = ImageTk.PhotoImage(img_resized)

        self.canvas.create_image(0, 0, anchor="nw", image=self.photo)


    def on_resize(self, event):
        # Redraw only when this Frame’s size changes.
        if event.widget is self:
            self.after_idle(self.redraw)

    def canvas_to_image_xy(self, cx, cy):
        """Convert Canvas coordinates back to the original image coordinates."""
        ix = cx / self.scale
        iy = cy / self.scale
        return ix, iy

    def on_move(self, event):
        ix, iy = self.canvas_to_image_xy(event.x, event.y)
        self.status.config(text=f"canvas=({event.x}, {event.y})  image=({ix:.1f}, {iy:.1f})")

    def on_click(self, event):
        ix, iy = self.canvas_to_image_xy(event.x, event.y)

        for hs in self.hotspots:
            x1, y1, x2, y2 = hs["rect"]
            if x1 <= ix <= x2 and y1 <= iy <= y2:

                # 只有有 quiz 的熱區才先出題
                if hs.get("quiz"):
                    q = hs["quiz"]
                    options_text = "\n".join([f"{i+1}. {opt}" for i, opt in enumerate(q["options"])])
                    ans = simpledialog.askinteger(
                        title=hs.get("title", "Quiz"),
                        prompt=f"{q['question']}\n\n{options_text}\n\nPlease enter the option number.（1-{len(q['options'])}）：",
                        parent=self.winfo_toplevel(),
                        minvalue=1,
                        maxvalue=len(q["options"])
                    )

                    if ans is None:
                        return

                    if (ans - 1) != q["answer"]:
                        messagebox.showerror("Incorrect.", q.get("wrong_msg", "The answer is incorrect. Please try again."),
                                             parent=self.winfo_toplevel())
                        return

                # 原本的彈窗
                popup = InfoPopup(self, hs.get("title", "Hits"), hs["text"])
                self.wait_window(popup)  # <<< 關鍵：等使用者按「確定」關掉視窗

                # 命中此熱區時輸出 zip
                if hs.get("export_zip_1", False):
                    self.export_zip_1(default_name="IAEA_database.zip")
                if hs.get("export_zip_2", False):
                    self.export_zip_2(default_name="prior spectrum.zip")
                if hs.get("export_zip_3", False):
                    self.export_zip_3(default_name="Target Station_Experimental Design.zip")

                return


    def export_zip_1(self, default_name="texts.zip"):
        iaea_database = base64.b64decode(cross_sections)

        downloads = Path.home() / "Downloads"
        if not downloads.exists():
            downloads = Path.home() / "Documents"

        default_path = downloads / default_name

        out_path = filedialog.asksaveasfilename(
            title="Export a compressed file.",
            initialdir=str(default_path.parent),
            initialfile=default_path.name,
            defaultextension=".zip",
            filetypes=[("ZIP files", "*.zip")],
        )
        if not out_path:
            return False

        Path(out_path).write_bytes(iaea_database)

        messagebox.showinfo(
            "Completed.",
            f"Verification successful.\n\nCompressed file exported:\n{out_path}\n\nPlease extract it yourself.",
           )

    def export_zip_2(self, default_name="texts.zip"):
        
        database_2 = base64.b64decode(prior_spectrum)
        downloads = Path.home() / "Downloads"

        if not downloads.exists():
            downloads = Path.home() / "Documents"

        default_path = downloads / default_name

        out_path = filedialog.asksaveasfilename(
            title="Export a compressed file.",
            initialdir=str(default_path.parent),
            initialfile=default_path.name,
            defaultextension=".zip",
            filetypes=[("ZIP files", "*.zip")],

        )
        if not out_path:
            return False

        Path(out_path).write_bytes(database_2)

        messagebox.showinfo(
            "Completed.",
            f"Verification successful.\n\nCompressed file exported:\n{out_path}\n\nPlease extract it yourself.",

        )

    
    def export_zip_3(self, default_name="texts.zip"):
        
        database_3 = base64.b64decode(Target_Station_Experimental_Design)

        downloads = Path.home() / "Downloads"
        if not downloads.exists():
            downloads = Path.home() / "Documents"

        default_path = downloads / default_name

        out_path = filedialog.asksaveasfilename(
            title="Export a compressed file.",
            initialdir=str(default_path.parent),
            initialfile=default_path.name,
            defaultextension=".zip",
            filetypes=[("ZIP files", "*.zip")],
              
        )
        if not out_path:
            return False

        Path(out_path).write_bytes(database_3)
        messagebox.showinfo(
            "Completed.",
            f"Verification successful.\n\nCompressed file exported:\n{out_path}\n\nPlease extract it yourself.",

        )


# -------------------------------------------------
# Standalone entry (for testing)
# -------------------------------------------------
if __name__ == "__main__":
    root = tk.Tk()
    root.title("Thermal Neutron Science Station")
    root.geometry("900x650")
    tab = StoryTab(root)
    tab.pack(fill="both", expand=True)
    root.mainloop()
    








