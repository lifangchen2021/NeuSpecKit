# -*- coding: utf-8 -*-
"""
Created on Thu May 15 13:20:18 2025

@author: user
"""


#%%
# SpecKit.py
import tkinter as tk
from tkinter import ttk

from Story_Chinese import StoryTab
from cross_section_plot import CrossSectionPlotTab
from cross_section_input_generator import create_cross_section_tab
from neutron_spectrum_solver import NeuralSolverApp
from spectrum_errorbar_viewer import SpectrumErrorBarApp
from spectrum_groupflux_comparison import SpectrumComparisonApp


def create_analysis_tab(parent):
    frame = tk.Frame(parent)
    app = SpectrumErrorBarApp(frame)
    if hasattr(app, "pack"):
        app.pack(fill="both", expand=True)
    return frame


class SpecKitApp:
    def __init__(self, root):
        root.title("NeuSpecKit - Neutron Spectrum Analysis Platform")
        default_font = ("Arial", 16)
        root.option_add("*Font", default_font)
        root.geometry("1200x1000")

        style = ttk.Style()
        style.configure("TNotebook.Tab", font=("Arial", 16))

        notebook = ttk.Notebook(root)
        notebook.pack(fill="both", expand=True)

        # Page 0: Story
        self.page0 = tk.Frame(notebook)
        self.story = StoryTab(self.page0)
        self.story.pack(fill="both", expand=True)

        # Page 1: Cross section plot
        self.page1 = tk.Frame(notebook)
        self.page1_plot = CrossSectionPlotTab(self.page1)
        self.page1_plot.pack(fill="both", expand=True)

        # Page 2: Data preparation
        self.page2 = create_cross_section_tab(notebook)

        # Page 3: Spectrum inversion
        self.page3 = tk.Frame(notebook)
        self.page3_solver = NeuralSolverApp(self.page3)
        if hasattr(self.page3_solver, "pack"):
            self.page3_solver.pack(fill="both", expand=True)

        # Page 4: Error analysis
        self.page4 = create_analysis_tab(notebook)

        # Page 5: Spectrum comparison
        self.page5 = tk.Frame(notebook)
        self.page5_app = SpectrumComparisonApp(self.page5)
        if hasattr(self.page5_app, "pack"):
            self.page5_app.pack(fill="both", expand=True)

        notebook.add(self.page0, text="0. Neutron Station")
        notebook.add(self.page1, text="1. Cross Section Plot")
        notebook.add(self.page2, text="2. Data Preparation")
        notebook.add(self.page3, text="3. Spectrum Inversion")
        notebook.add(self.page4, text="4. Error Analysis")
        notebook.add(self.page5, text="5. Spectrum Comparison")

        
        def on_tab_changed(event):
            tab = event.widget.nametowidget(event.widget.select())
            if tab is self.page0:
                self.story.redraw()

        notebook.bind("<<NotebookTabChanged>>", on_tab_changed)


if __name__ == "__main__":
    root = tk.Tk()
    app = SpecKitApp(root)
    root.mainloop()

