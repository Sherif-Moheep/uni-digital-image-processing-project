import numpy as np
from PIL import Image
import customtkinter as ctk


class ImageViewer(ctk.CTkFrame):
    def __init__(self, master, **kwargs):
        super().__init__(master, fg_color="transparent", **kwargs)

        self.grid_columnconfigure((0, 1), weight=1)
        self.grid_rowconfigure(0, weight=1)

        self._build_cards()

    def _build_cards(self):
        # --- Left Card: Input Image ---
        self.left_card = ctk.CTkFrame(self, fg_color="#27272a", corner_radius=10)
        self.left_card.grid(row=0, column=0, padx=(0, 8), pady=0, sticky="nsew")
        self.left_card.grid_rowconfigure(1, weight=1)
        self.left_card.grid_columnconfigure(0, weight=1)

        self.lbl_input_title = ctk.CTkLabel(
            self.left_card, 
            text="Input / Current Image", 
            font=ctk.CTkFont(size=12, weight="bold"), 
            text_color="#a1a1aa"
        )
        self.lbl_input_title.grid(row=0, column=0, padx=10, pady=(10, 4), sticky="w")

        self.canvas_input = ctk.CTkLabel(
            self.left_card, 
            text="[Open an image to start]", 
            text_color="#71717a"
        )
        self.canvas_input.grid(row=1, column=0, padx=10, pady=10, sticky="nsew")

        # --- Right Card: Processed Output Image ---
        self.right_card = ctk.CTkFrame(self, fg_color="#27272a", corner_radius=10)
        self.right_card.grid(row=0, column=1, padx=(8, 0), pady=0, sticky="nsew")
        self.right_card.grid_rowconfigure(1, weight=1)
        self.right_card.grid_columnconfigure(0, weight=1)

        self.lbl_output_title = ctk.CTkLabel(
            self.right_card, 
            text="Enhanced Output Image", 
            font=ctk.CTkFont(size=12, weight="bold"), 
            text_color="#34d399"
        )
        self.lbl_output_title.grid(row=0, column=0, padx=10, pady=(10, 4), sticky="w")

        self.canvas_output = ctk.CTkLabel(
            self.right_card, 
            text="[Filtered image will appear here]", 
            text_color="#71717a"
        )
        self.canvas_output.grid(row=1, column=0, padx=10, pady=10, sticky="nsew")

    def set_images(self, input_img: np.ndarray, output_img: np.ndarray):
        """Updates both image displays with scaling."""
        if input_img is not None:
            self._render_image(input_img, self.canvas_input)
        if output_img is not None:
            self._render_image(output_img, self.canvas_output)

    def _render_image(self, img_array: np.ndarray, target_label: ctk.CTkLabel):
        if len(img_array.shape) == 2:
            pil_img = Image.fromarray(img_array, mode='L')
        else:
            pil_img = Image.fromarray(img_array, mode='RGB')

        max_w, max_h = 440, 350
        orig_w, orig_h = pil_img.size
        scale = min(max_w / orig_w, max_h / orig_h)
        disp_w = max(1, int(orig_w * scale))
        disp_h = max(1, int(orig_h * scale))

        ctk_img = ctk.CTkImage(light_image=pil_img, dark_image=pil_img, size=(disp_w, disp_h))
        target_label.configure(image=ctk_img, text="")
