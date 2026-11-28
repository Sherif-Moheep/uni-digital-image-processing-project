import customtkinter as ctk


class Sidebar(ctk.CTkScrollableFrame):
    def __init__(
        self,
        master,
        on_open_image,
        on_load_sample,
        on_reset,
        on_save,
        on_apply_noise,
        on_apply_filter,
        **kwargs
    ):
        super().__init__(master, width=320, corner_radius=0, **kwargs)

        self.on_open_image = on_open_image
        self.on_load_sample = on_load_sample
        self.on_reset = on_reset
        self.on_save = on_save
        self.on_apply_noise_cb = on_apply_noise
        self.on_apply_filter_cb = on_apply_filter

        self.grid_columnconfigure(0, weight=1)
        self._build_widgets()

    def _build_widgets(self):
        # 1. File Actions
        file_frame = ctk.CTkFrame(self)
        file_frame.grid(row=2, column=0, padx=10, pady=5, sticky="ew")
        file_frame.grid_columnconfigure((0, 1), weight=1)

        lbl_file = ctk.CTkLabel(file_frame, text="Image Source", font=ctk.CTkFont(size=11, weight="bold"), text_color="#3b8ed0")
        lbl_file.grid(row=0, column=0, columnspan=2, padx=10, pady=(8, 4), sticky="w")

        btn_open = ctk.CTkButton(file_frame, text="Open Image", command=self.on_open_image)
        btn_open.grid(row=1, column=0, padx=5, pady=4, sticky="ew")

        btn_sample = ctk.CTkButton(file_frame, text="Load Cameraman", fg_color="#334155", hover_color="#475569", command=self.on_load_sample)
        btn_sample.grid(row=1, column=1, padx=5, pady=4, sticky="ew")

        btn_reset = ctk.CTkButton(file_frame, text="Reset to Clean", fg_color="#475569", hover_color="#64748b", command=self.on_reset)
        btn_reset.grid(row=2, column=0, padx=5, pady=(2, 8), sticky="ew")

        btn_save = ctk.CTkButton(file_frame, text="Save Output", fg_color="#0f766e", hover_color="#115e59", command=self.on_save)
        btn_save.grid(row=2, column=1, padx=5, pady=(2, 8), sticky="ew")

        # 2. Noise Injection
        noise_frame = ctk.CTkFrame(self)
        noise_frame.grid(row=3, column=0, padx=10, pady=10, sticky="ew")
        noise_frame.grid_columnconfigure(0, weight=1)

        lbl_noise = ctk.CTkLabel(noise_frame, text="1. Inject Noise (Demo / Testing)", font=ctk.CTkFont(size=11, weight="bold"), text_color="#3b8ed0")
        lbl_noise.grid(row=0, column=0, padx=10, pady=(8, 4), sticky="w")

        self.noise_type_seg = ctk.CTkSegmentedButton(noise_frame, values=["Salt & Pepper", "Gaussian"])
        self.noise_type_seg.set("Salt & Pepper")
        self.noise_type_seg.grid(row=1, column=0, padx=10, pady=4, sticky="ew")

        self.lbl_noise_val = ctk.CTkLabel(noise_frame, text="Noise Amount: 10%", font=ctk.CTkFont(size=11))
        self.lbl_noise_val.grid(row=2, column=0, padx=10, pady=(4, 0), sticky="w")

        self.noise_slider = ctk.CTkSlider(noise_frame, from_=1, to=50, number_of_steps=49, command=self._on_noise_slider)
        self.noise_slider.set(10)
        self.noise_slider.grid(row=3, column=0, padx=10, pady=(0, 6), sticky="ew")

        btn_noise = ctk.CTkButton(noise_frame, text="Add Noise to Input", fg_color="#b45309", hover_color="#d97706", command=self._trigger_noise)
        btn_noise.grid(row=4, column=0, padx=10, pady=(2, 10), sticky="ew")

        # 3. Spatial Filters
        filter_frame = ctk.CTkFrame(self)
        filter_frame.grid(row=4, column=0, padx=10, pady=5, sticky="ew")
        filter_frame.grid_columnconfigure(0, weight=1)

        lbl_filter = ctk.CTkLabel(filter_frame, text="2. Spatial Filter Operation", font=ctk.CTkFont(size=11, weight="bold"), text_color="#3b8ed0")
        lbl_filter.grid(row=0, column=0, padx=10, pady=(8, 4), sticky="w")

        self.filter_options = [
            "Average (Box) Filter",
            "Gaussian Low-Pass",
            "Median Filter",
            "High-Pass (Sharpening)",
            "Histogram Equalization"
        ]
        self.selected_filter = ctk.StringVar(value=self.filter_options[2])
        self.dropdown = ctk.CTkOptionMenu(
            filter_frame, 
            values=self.filter_options, 
            variable=self.selected_filter, 
            command=self._on_filter_changed
        )
        self.dropdown.grid(row=1, column=0, padx=10, pady=4, sticky="ew")

        # Kernel Slider
        self.lbl_kernel = ctk.CTkLabel(filter_frame, text="Kernel Size: 3 × 3", font=ctk.CTkFont(size=11))
        self.lbl_kernel.grid(row=2, column=0, padx=10, pady=(6, 0), sticky="w")

        self.kernel_slider = ctk.CTkSlider(filter_frame, from_=1, to=5, number_of_steps=4, command=self._on_kernel_slider)
        self.kernel_slider.set(1)
        self.kernel_slider.grid(row=3, column=0, padx=10, pady=(0, 6), sticky="ew")

        # Extra Parameter Slider (Sigma or Strength)
        self.extra_param_frame = ctk.CTkFrame(filter_frame, fg_color="transparent")
        self.extra_param_frame.grid(row=4, column=0, padx=10, pady=2, sticky="ew")
        self.extra_param_frame.grid_columnconfigure(0, weight=1)

        self.lbl_extra_param = ctk.CTkLabel(self.extra_param_frame, text="Parameter: 1.0", font=ctk.CTkFont(size=11))
        self.lbl_extra_param.grid(row=0, column=0, sticky="w")

        self.extra_slider = ctk.CTkSlider(self.extra_param_frame, from_=5, to=50, number_of_steps=45, command=self._on_extra_slider)
        self.extra_slider.set(15)
        self.extra_slider.grid(row=1, column=0, pady=(0, 6), sticky="ew")

        btn_run = ctk.CTkButton(
            filter_frame, 
            text="Apply Filter", 
            font=ctk.CTkFont(size=13, weight="bold"),
            fg_color="#059669", 
            hover_color="#10b981", 
            height=36,
            command=self._trigger_filter
        )
        btn_run.grid(row=5, column=0, padx=10, pady=(10, 12), sticky="ew")

        self._update_slider_visibility()

    def _on_noise_slider(self, val):
        self.lbl_noise_val.configure(text=f"Noise Amount: {int(val)}%")

    def _on_kernel_slider(self, val):
        k = [3, 5, 7, 9, 11][int(val) - 1]
        self.lbl_kernel.configure(text=f"Kernel Size: {k} × {k}")

    def _on_extra_slider(self, val):
        op = self.selected_filter.get()
        if "Gaussian" in op:
            self.lbl_extra_param.configure(text=f"Gaussian Sigma: {(val / 10):.1f}")
        elif "High-Pass" in op:
            self.lbl_extra_param.configure(text=f"Sharpen Strength (k): {(val / 10):.1f}")

    def _on_filter_changed(self, choice):
        self._update_slider_visibility()

    def _update_slider_visibility(self):
        op = self.selected_filter.get()
        if op == "Histogram Equalization":
            self.kernel_slider.configure(state="disabled")
            self.lbl_kernel.configure(text_color="gray")
            self.extra_param_frame.grid_remove()
        elif op == "Gaussian Low-Pass":
            self.kernel_slider.configure(state="normal")
            self.lbl_kernel.configure(text_color="white")
            self.extra_param_frame.grid()
            val = self.extra_slider.get()
            self.lbl_extra_param.configure(text=f"Gaussian Sigma: {(val / 10):.1f}")
        elif op == "High-Pass (Sharpening)":
            self.kernel_slider.configure(state="normal")
            self.lbl_kernel.configure(text_color="white")
            self.extra_param_frame.grid()
            val = self.extra_slider.get()
            self.lbl_extra_param.configure(text=f"Sharpen Strength (k): {(val / 10):.1f}")
        else:
            self.kernel_slider.configure(state="normal")
            self.lbl_kernel.configure(text_color="white")
            self.extra_param_frame.grid_remove()

    def _trigger_noise(self):
        noise_type = self.noise_type_seg.get()
        amount = self.noise_slider.get() / 100.0
        self.on_apply_noise_cb(noise_type, amount)

    def _trigger_filter(self):
        op = self.selected_filter.get()
        k = [3, 5, 7, 9, 11][int(self.kernel_slider.get()) - 1]
        extra = self.extra_slider.get() / 10.0
        self.on_apply_filter_cb(op, k, extra)
