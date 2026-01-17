"""
Dithering Algorithms for E-Ink Displays

E-ink displays typically support limited grayscale (1-bit to 4-bit).
These algorithms convert continuous-tone images to discrete levels
while preserving visual quality.

Supported algorithms:
- Floyd-Steinberg: Best quality, error diffusion
- Ordered (Bayer): Faster, pattern-based
- None: Simple threshold
"""

from typing import Literal

import numpy as np
from PIL import Image

DitherAlgorithm = Literal["floyd_steinberg", "ordered", "none"]


def apply_dithering(
    image: Image.Image,
    algorithm: DitherAlgorithm = "floyd_steinberg",
    threshold: int = 128,
) -> Image.Image:
    """
    Apply dithering to convert a grayscale image to 1-bit.

    Args:
        image: Input PIL Image (will be converted to grayscale)
        algorithm: Dithering algorithm to use
        threshold: Threshold for 'none' algorithm (0-255)

    Returns:
        Dithered grayscale image (still in 'L' mode for flexibility)
    """
    # Ensure grayscale
    if image.mode != "L":
        image = image.convert("L")

    if algorithm == "floyd_steinberg":
        return _floyd_steinberg_dither(image)
    elif algorithm == "ordered":
        return _ordered_dither(image)
    else:  # "none"
        return _threshold_dither(image, threshold)


def _floyd_steinberg_dither(image: Image.Image) -> Image.Image:
    """
    Floyd-Steinberg error diffusion dithering.

    This produces the highest quality results by distributing
    quantization error to neighboring pixels.

    Error distribution pattern:
           X   7/16
       3/16 5/16 1/16
    """
    # Convert to numpy for faster processing
    pixels = np.array(image, dtype=np.float32)
    height, width = pixels.shape

    for y in range(height):
        for x in range(width):
            old_pixel = pixels[y, x]
            # Quantize to 0 or 255
            new_pixel = 255.0 if old_pixel > 127 else 0.0
            pixels[y, x] = new_pixel

            # Calculate error
            error = old_pixel - new_pixel

            # Distribute error to neighbors
            if x + 1 < width:
                pixels[y, x + 1] += error * 7 / 16
            if y + 1 < height:
                if x > 0:
                    pixels[y + 1, x - 1] += error * 3 / 16
                pixels[y + 1, x] += error * 5 / 16
                if x + 1 < width:
                    pixels[y + 1, x + 1] += error * 1 / 16

    # Clip values and convert back
    pixels = np.clip(pixels, 0, 255).astype(np.uint8)
    return Image.fromarray(pixels, mode="L")


def _ordered_dither(image: Image.Image) -> Image.Image:
    """
    Ordered dithering using a Bayer matrix.

    Faster than Floyd-Steinberg but produces visible patterns.
    Good for text and UI elements.
    """
    # 8x8 Bayer matrix (normalized to 0-255)
    bayer_matrix = np.array(
        [
            [0, 32, 8, 40, 2, 34, 10, 42],
            [48, 16, 56, 24, 50, 18, 58, 26],
            [12, 44, 4, 36, 14, 46, 6, 38],
            [60, 28, 52, 20, 62, 30, 54, 22],
            [3, 35, 11, 43, 1, 33, 9, 41],
            [51, 19, 59, 27, 49, 17, 57, 25],
            [15, 47, 7, 39, 13, 45, 5, 37],
            [63, 31, 55, 23, 61, 29, 53, 21],
        ],
        dtype=np.float32,
    )
    # Normalize to 0-255
    bayer_matrix = (bayer_matrix / 64.0) * 255

    pixels = np.array(image, dtype=np.float32)
    height, width = pixels.shape

    # Tile the Bayer matrix across the image
    threshold_map = np.tile(
        bayer_matrix, (height // 8 + 1, width // 8 + 1)
    )[:height, :width]

    # Apply threshold
    result = np.where(pixels > threshold_map, 255, 0).astype(np.uint8)
    return Image.fromarray(result, mode="L")


def _threshold_dither(image: Image.Image, threshold: int = 128) -> Image.Image:
    """
    Simple threshold dithering.

    Fast but low quality - produces harsh transitions.
    """
    pixels = np.array(image)
    result = np.where(pixels > threshold, 255, 0).astype(np.uint8)
    return Image.fromarray(result, mode="L")


def quantize_to_levels(image: Image.Image, levels: int = 16) -> Image.Image:
    """
    Quantize image to a specific number of gray levels.

    Useful for 4-bit e-ink displays that support 16 shades.

    Args:
        image: Input grayscale image
        levels: Number of output levels (2-256)

    Returns:
        Quantized image
    """
    if image.mode != "L":
        image = image.convert("L")

    pixels = np.array(image, dtype=np.float32)

    # Quantize
    step = 256 / levels
    quantized = (pixels // step) * step + (step / 2)
    quantized = np.clip(quantized, 0, 255).astype(np.uint8)

    return Image.fromarray(quantized, mode="L")
