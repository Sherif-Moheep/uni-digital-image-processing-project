import cv2
import numpy as np


def apply_average_filter(image: np.ndarray, kernel_size: int = 3) -> np.ndarray:
    """
    Applies a uniform average (box) low-pass filter to smooth an image.

    Args:
        image: Input numpy array (uint8 grayscale or RGB).
        kernel_size: Odd width/height of the square neighborhood window (e.g., 3 = 3x3).
    """
    if kernel_size % 2 == 0:
        kernel_size += 1
    kernel_size = max(1, kernel_size)
    # cv2.blur(src, ksize): replaces each pixel with the unweighted mean of its (w, h) window
    return cv2.blur(image, (kernel_size, kernel_size))


def apply_gaussian_low_pass_filter(image: np.ndarray, kernel_size: int = 3, sigma: float = 1.0) -> np.ndarray:
    """
    Applies a Gaussian low-pass filter to reduce high-frequency noise smoothly.

    Args:
        image: Input numpy array (uint8 grayscale or RGB).
        kernel_size: Odd width/height of the Gaussian window (e.g., 3 = 3x3).
        sigma: Standard deviation controlling blur spread (larger = stronger blur).
    """
    if kernel_size % 2 == 0:
        kernel_size += 1
    kernel_size = max(1, kernel_size)
    # cv2.GaussianBlur(src, ksize, sigmaX, sigmaY): equal sigmaX/sigmaY gives a circular blur
    return cv2.GaussianBlur(image, (kernel_size, kernel_size), sigmaX=sigma, sigmaY=sigma)


def apply_median_filter(image: np.ndarray, kernel_size: int = 3) -> np.ndarray:
    """
    Applies a non-linear median filter, effective for removing salt-and-pepper noise.

    Args:
        image: Input numpy array (uint8 grayscale or RGB).
        kernel_size: Odd square window size (must be odd and >= 1).
    """
    if kernel_size % 2 == 0:
        kernel_size += 1
    kernel_size = max(1, kernel_size)
    # cv2.medianBlur(src, ksize): takes a single int ksize (square window) and picks the middle sorted intensity
    return cv2.medianBlur(image, kernel_size)


def apply_highpass_unsharp_masking_filter(image: np.ndarray, kernel_size: int = 3, strength: float = 1.0) -> np.ndarray:
    """
    Applies a high-pass sharpening filter using Unsharp Masking:
    Sharpened = Original + strength * (Original - GaussianBlur)

    Args:
        image: Input numpy array (uint8 grayscale or RGB).
        kernel_size: Odd window size for the Gaussian low-pass step.
        strength: Sharpening multiplier k (1.0 = standard unsharp mask, >1.0 = high-boost).
    """
    if kernel_size % 2 == 0:
        kernel_size += 1
    kernel_size = max(1, kernel_size)
    
    # 1. Obtain blurred low-pass version (sigma fixed at 1.5 since GUI slider controls strength)
    blurred = cv2.GaussianBlur(image, (kernel_size, kernel_size), sigmaX=1.5, sigmaY=1.5)
    
    # 2. Subtract to isolate high frequencies (mask)
    # Cast to float to avoid uint8 underflow/wrap-around
    img_f = image.astype(np.float32)
    blur_f = blurred.astype(np.float32)
    mask = img_f - blur_f
    
    # 3. Add back scaled high-frequency detail
    sharpened = img_f + (strength * mask)
    
    # 4. Clip back to valid [0, 255] byte range
    return np.clip(sharpened, 0, 255).astype(np.uint8)