import numpy as np


def add_salt_and_pepper_noise(image: np.ndarray, prob: float = 0.05) -> np.ndarray:
    """
    Injects Salt-and-Pepper (impulse) noise into an image.
    
    Args:
        image: Original numpy array (uint8).
        prob: Fraction of pixels to corrupt (e.g. 0.05 = 5%).
    """
    noisy = image.copy()
    # [:2] takes only (height, width), ignoring color channels if RGB
    height, width = image.shape[:2]
    total_pixels = height * width

    num_salt = int(np.ceil(prob * total_pixels * 0.5))
    num_pepper = int(np.ceil(prob * total_pixels * 0.5))

    # Salt (white pixels = 255): randint(low_inclusive, high_exclusive, size)
    # Pass num_salt as size to generate an array of coordinates at once (omitting it returns 1 int)
    salt_rows = np.random.randint(0, height, num_salt)
    salt_cols = np.random.randint(0, width, num_salt)
    # Pair each (salt_rows[i], salt_cols[i]) coordinate and set those pixels to 255
    noisy[salt_rows, salt_cols] = 255

    # Pepper (black pixels = 0): pick fresh random coordinates and set to 0
    pepper_rows = np.random.randint(0, height, num_pepper)
    pepper_cols = np.random.randint(0, width, num_pepper)
    noisy[pepper_rows, pepper_cols] = 0

    return noisy


def add_gaussian_noise(image: np.ndarray, sigma: float = 25.0) -> np.ndarray:
    """
    Injects additive Gaussian noise: g(x, y) = f(x, y) + eta(x, y)
    
    Args:
        image: Original numpy array (uint8).
        sigma: Standard deviation of Gaussian distribution.
    """
    # normal(loc=mean, scale=std_dev, size=output_shape) generates random noise matching image shape
    gauss = np.random.normal(0, sigma, image.shape)

    noisy = image.astype(np.float32) + gauss
    return np.clip(noisy, 0, 255).astype(np.uint8)
