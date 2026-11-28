import cv2
import numpy as np


def apply_histogram_equalization(image: np.ndarray) -> np.ndarray:
    """
    Applies histogram equalization to improve contrast.
    Supports both grayscale and RGB images (uses YCrCb luminance channel for color).

    Args:
        image: Input numpy array (uint8 grayscale or RGB).
    """
    # Check for 2D grayscale (H, W) or 3D single-channel grayscale (H, W, 1)
    if len(image.shape) == 2 or image.shape[2] == 1:
        # [:, :, 0] grabs all rows/cols from channel 0 so cv2.equalizeHist gets a 2D array
        gray = image if len(image.shape) == 2 else image[:, :, 0]
        return cv2.equalizeHist(gray)
    else:
        # Convert RGB -> YCrCb so brightness (Y) is separated from color (Cr, Cb)
        ycrcb = cv2.cvtColor(image, cv2.COLOR_RGB2YCrCb)
        # Equalize only channel 0 (Y = luminance) so colors/hues don't shift
        ycrcb[:, :, 0] = cv2.equalizeHist(ycrcb[:, :, 0])
        return cv2.cvtColor(ycrcb, cv2.COLOR_YCrCb2RGB)


def compute_histogram(image: np.ndarray) -> np.ndarray:
    """
    Computes a 256-bin intensity histogram for visualization.

    Args:
        image: Input numpy array (uint8 grayscale or RGB).

    Returns:
        1D array of length 256 with pixel counts for intensities 0..255.
    """
    # For RGB/RGBA images, convert to grayscale first to get one overall brightness histogram
    if len(image.shape) == 3 and image.shape[2] >= 3:
        gray = cv2.cvtColor(image, cv2.COLOR_RGB2GRAY)
    else:
        gray = image
    # cv2.calcHist(images, channels, mask=None (all pixels), histSize=256 bins, ranges=[0, 256))
    hist = cv2.calcHist([gray], [0], None, [256], [0, 256])
    # flatten() turns the (256, 1) 2D matrix into a 1D (256,) array for Matplotlib bar charts
    return hist.flatten()
