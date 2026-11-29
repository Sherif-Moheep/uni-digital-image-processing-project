# Image Enhancement in the Spatial Domain

A desktop GUI built with Python and CustomTkinter for experimenting with spatial-domain image enhancement techniques (Digital Image Processing course practical project).

Load an image (or use the bundled `cameraman.png` sample), optionally inject noise to test denoising behavior, apply a spatial filter, and compare the input and output side by side alongside their 256-bin pixel intensity histograms.

![App Screenshot](docs/app_screenshot.png)

## What It Does

### Noise Injection (for testing filters)
- **Salt & Pepper**: Corrupts a configurable fraction of pixels (`1%`–`50%`) with random white (`255`) and black (`0`) impulses.
- **Additive Gaussian**: Adds zero-mean Gaussian noise (`sigma` scaled from `0.8` to `40.0` via the `1%`–`50%` slider).

### Spatial Filters & Contrast Enhancement
| Operation | Method | Parameters | Notes |
| --- | --- | --- | --- |
| Average Filter | `cv2.blur` | Kernel `3×3` – `11×11` | Uniform low-pass smoothing |
| Gaussian Low-Pass | `cv2.GaussianBlur` | Kernel `3×3` – `11×11`, `sigma` `0.5` – `5.0` | Smooth noise reduction |
| Median Filter | `cv2.medianBlur` | Kernel `3×3` – `11×11` | Non-linear; targets impulse noise |
| High-Pass (Sharpening) | Unsharp Masking | Kernel `3×3` – `11×11`, strength `k` `0.5` – `5.0` | `Original + k * (Original - GaussianBlur)` (`sigma=1.5`) |
| Histogram Equalization | `cv2.equalizeHist` | — | Direct on grayscale; equalizes `Y` (luminance) in `YCrCb` for RGB |

### Interface Features
- **Side-by-Side Viewer**: Displays the current input image next to the processed output.
- **Live Histograms**: Embedded Matplotlib 256-bin intensity histograms update on every noise/filter change (RGB images are converted to grayscale when computing the brightness distribution).
- **Sample & Custom Images**: Auto-loads `assets/samples/cameraman.png` on startup, supports opening `.png`, `.jpg`, `.jpeg`, `.bmp`, and `.tif`/`.tiff` files, resetting back to the clean original, and exporting the processed output as `.png` or `.jpg`.

## Project Structure

```text
.
├── main.py                   # Entry point (launches App)
├── requirements.txt          # Python dependencies
├── assets/samples/           # Bundled test images (cameraman.png, lena.jpg, lena_B&W.jpg)
├── docs/                     # README assets (app_screenshot.png)
├── output/                   # Saved experiment comparison figures
├── core/
│   ├── noise.py              # Salt & pepper and Gaussian noise generators
│   ├── filters.py            # Average, Gaussian, median, and unsharp masking filters
│   └── histogram.py          # Grayscale/YCrCb histogram equalization & 256-bin histogram
└── gui/
    ├── app.py                # Main CustomTkinter window and state management
    └── components/
        ├── sidebar.py        # File actions, noise controls, filter/parameter sliders
        ├── viewer.py         # Side-by-side input/output image display
        └── histogram_view.py # Embedded Matplotlib before/after histograms
```

## How to Start

### Prerequisites
- Python 3.10+

### 1. Clone the repository
```bash
git clone https://github.com/Sherif-Moheep/uni-digital-image-processing-project.git
cd uni-digital-image-processing-project
```

### 2. Create and activate a virtual environment (recommended)

**Windows (PowerShell):**
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**macOS / Linux:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the app
```bash
python main.py
```

## Tech Stack
- [CustomTkinter](https://github.com/TomSchimansky/CustomTkinter) for the desktop UI
- OpenCV & NumPy for image processing
- Matplotlib for histogram plotting
- Pillow for displaying images inside the viewer


## Team & Supervision
- **Course**: Digital Image Processing
- **Professor**: Dr. Ghada El-Taweel
- **Teaching Assistant**: Youssef Mahmoud
- **Team Members**:
  - Sherif Moheep Mahmoud
  - Mohamed Ehab Mostafa Hassan
  - Mohamed Ahmed Ibrahim Ibrahim
  - Mohamed Ehab Mohamed Helal
  - Mahmoud Mohamed Hussein
  - Abdelrahman Mohamed Saad Fares
  - Mohamed Ahmed Mohamed Mohamed Mostafa
  - Mohamed Osama Mohamed Mohamed
  - Abdelrahman Maher Hussein
  - Youssef Mohamed Nasr El-Din
