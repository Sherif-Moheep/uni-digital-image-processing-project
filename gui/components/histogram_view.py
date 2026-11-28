import numpy as np
import customtkinter as ctk

import matplotlib
matplotlib.use("TkAgg")
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

from core.histogram import compute_histogram


class HistogramView(ctk.CTkFrame):
    def __init__(self, master, **kwargs):
        super().__init__(master, fg_color="#27272a", corner_radius=10, height=180, **kwargs)

        lbl_title = ctk.CTkLabel(
            self, 
            text="Pixel Intensity Histograms (Before vs. After)", 
            font=ctk.CTkFont(size=11, weight="bold"), 
            text_color="#a1a1aa"
        )
        lbl_title.pack(anchor="w", padx=12, pady=(6, 2))

        # Matplotlib embedded canvas
        self.fig = Figure(figsize=(8, 1.8), dpi=100, facecolor='#27272a')
        self.ax1 = self.fig.add_subplot(121)
        self.ax2 = self.fig.add_subplot(122)
        self._style_axis(self.ax1, "Input Histogram")
        self._style_axis(self.ax2, "Output Histogram")
        self.fig.tight_layout()

        self.canvas = FigureCanvasTkAgg(self.fig, master=self)
        self.canvas.get_tk_widget().pack(fill="both", expand=True, padx=8, pady=(0, 6))

    def _style_axis(self, ax, title):
        ax.set_facecolor('#18181b')
        ax.set_title(title, color='#e4e4e7', fontsize=9, pad=3)
        ax.tick_params(colors='#a1a1aa', labelsize=7)
        ax.set_xlim([0, 256])
        for spine in ax.spines.values():
            spine.set_color('#3f3f46')

    def update_histograms(self, input_img: np.ndarray, output_img: np.ndarray):
        """Recomputes and draws the 256-bin histograms."""
        if input_img is None or output_img is None:
            return

        h_in = compute_histogram(input_img)
        h_out = compute_histogram(output_img)

        self.ax1.clear()
        self.ax2.clear()

        self._style_axis(self.ax1, "Input Histogram")
        self._style_axis(self.ax2, "Output Histogram")

        bins = np.arange(256)
        self.ax1.bar(bins, h_in, width=1.0, color='#38bdf8', alpha=0.85)
        self.ax2.bar(bins, h_out, width=1.0, color='#34d399', alpha=0.85)

        self.fig.tight_layout()
        self.canvas.draw()
