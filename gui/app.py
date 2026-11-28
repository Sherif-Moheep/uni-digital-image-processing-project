import os
import cv2
import numpy as np
import customtkinter as ctk
from tkinter import filedialog, messagebox

from gui.components import Sidebar, ImageViewer, HistogramView
from core.filters import (
    apply_average_filter,
    apply_gaussian_low_pass_filter,
    apply_median_filter,
    apply_highpass_unsharp_masking_filter
)
from core.histogram import apply_histogram_equalization
from core.noise import add_salt_and_pepper_noise, add_gaussian_noise


class ImageStudioApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # Window Configuration
        self.title("Image Enhancement in the Spatial Domain")
        self.geometry("1300x840")
        self.minsize(1100, 750)
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

        # Image States
        self.clean_original = None     # Pristine clean image for resets
        self.current_input = None      # Current input (could have noise added)
        self.processed_image = None    # Result after applying spatial filter
        self.is_color = False

        self._create_layout()

        # Auto-load benchmark Cameraman if present
        sample_path = os.path.join("assets", "samples", "cameraman.png")
        if os.path.exists(sample_path):
            self.load_image_from_path(sample_path)

    def _create_layout(self):
        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(0, weight=0)
        self.grid_columnconfigure(1, weight=1)

        # 1. Left Sidebar
        self.sidebar = Sidebar(
            self,
            on_open_image=self.on_open_image,
            on_load_sample=self.on_load_sample,
            on_reset=self.on_reset_image,
            on_save=self.on_save_image,
            on_apply_noise=self.on_apply_noise,
            on_apply_filter=self.on_apply_filter
        )
        self.sidebar.grid(row=0, column=0, sticky="nsew")

        # 2. Right Main Panel
        main_panel = ctk.CTkFrame(self, corner_radius=0, fg_color="#18181b")
        main_panel.grid(row=0, column=1, sticky="nsew", padx=0, pady=0)
        main_panel.grid_rowconfigure(0, weight=0)  # Status
        main_panel.grid_rowconfigure(1, weight=1)  # Viewer
        main_panel.grid_rowconfigure(2, weight=0)  # Histogram
        main_panel.grid_columnconfigure(0, weight=1)

        # Status Bar
        status_bar = ctk.CTkFrame(main_panel, fg_color="#27272a", height=42, corner_radius=8)
        status_bar.grid(row=0, column=0, padx=15, pady=(15, 10), sticky="ew")
        status_bar.grid_columnconfigure(0, weight=1)

        self.lbl_status = ctk.CTkLabel(
            status_bar, 
            text="Ready | No image loaded", 
            font=ctk.CTkFont(size=12, weight="bold"),
            text_color="#e4e4e7"
        )
        self.lbl_status.grid(row=0, column=0, padx=15, pady=8, sticky="w")

        # Center Viewer Component
        self.viewer = ImageViewer(main_panel)
        self.viewer.grid(row=1, column=0, padx=15, pady=5, sticky="nsew")

        # Bottom Histogram Component
        self.hist_view = HistogramView(main_panel)
        self.hist_view.grid(row=2, column=0, padx=15, pady=(10, 15), sticky="ew")

    # ---------------- Application Actions ----------------

    def on_open_image(self):
        path = filedialog.askopenfilename(
            title="Select an Image",
            filetypes=[("Image Files", "*.png *.jpg *.jpeg *.bmp *.tif *.tiff")]
        )
        if path:
            self.load_image_from_path(path)

    def on_load_sample(self):
        path = os.path.join("assets", "samples", "cameraman.png")
        if os.path.exists(path):
            self.load_image_from_path(path)
        else:
            messagebox.showwarning("Not Found", f"Sample image not found at {path}")

    def load_image_from_path(self, path: str):
        bgr = cv2.imread(path)
        if bgr is None:
            messagebox.showerror("Error", f"Failed to load image from: {path}")
            return

        if len(bgr.shape) == 3 and np.array_equal(bgr[:, :, 0], bgr[:, :, 1]) and np.array_equal(bgr[:, :, 0], bgr[:, :, 2]):
            self.clean_original = bgr[:, :, 0]
            self.is_color = False
        else:
            self.clean_original = cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB)
            self.is_color = True

        self.current_input = self.clean_original.copy()
        self.processed_image = self.clean_original.copy()

        filename = os.path.basename(path)
        h, w = self.clean_original.shape[:2]
        color_mode = "RGB Color" if self.is_color else "Grayscale"
        self.lbl_status.configure(text=f"{filename}  |  {w} × {h} px  |  {color_mode}")

        self._refresh()

    def on_reset_image(self):
        if self.clean_original is None:
            return
        self.current_input = self.clean_original.copy()
        self.processed_image = self.clean_original.copy()
        self._refresh()

    def on_apply_noise(self, noise_type: str, amount: float):
        if self.clean_original is None:
            messagebox.showinfo("No Image", "Please open an image first.")
            return

        if noise_type == "Salt & Pepper":
            self.current_input = add_salt_and_pepper_noise(self.clean_original, prob=amount)
        elif noise_type == "Gaussian":
            sigma = amount * 80.0
            self.current_input = add_gaussian_noise(self.clean_original, sigma=sigma)

        self.processed_image = self.current_input.copy()
        self._refresh()

    def on_apply_filter(self, op: str, k: int, extra: float):
        if self.current_input is None:
            messagebox.showinfo("No Image", "Please open an image first.")
            return

        if op == "Average (Box) Filter":
            self.processed_image = apply_average_filter(self.current_input, kernel_size=k)
        elif op == "Gaussian Low-Pass":
            self.processed_image = apply_gaussian_low_pass_filter(self.current_input, kernel_size=k, sigma=extra)
        elif op == "Median Filter":
            self.processed_image = apply_median_filter(self.current_input, kernel_size=k)
        elif op == "High-Pass (Sharpening)":
            self.processed_image = apply_highpass_unsharp_masking_filter(self.current_input, kernel_size=k, strength=extra)
        elif op == "Histogram Equalization":
            self.processed_image = apply_histogram_equalization(self.current_input)

        self._refresh()

    def on_save_image(self):
        if self.processed_image is None:
            messagebox.showinfo("No Image", "No processed image to save.")
            return

        save_path = filedialog.asksaveasfilename(
            defaultextension=".png",
            filetypes=[("PNG Image", "*.png"), ("JPEG Image", "*.jpg")]
        )
        if save_path:
            out = cv2.cvtColor(self.processed_image, cv2.COLOR_RGB2BGR) if self.is_color else self.processed_image
            cv2.imwrite(save_path, out)
            messagebox.showinfo("Saved", f"Image saved successfully to:\n{save_path}")

    def _refresh(self):
        self.viewer.set_images(self.current_input, self.processed_image)
        self.hist_view.update_histograms(self.current_input, self.processed_image)