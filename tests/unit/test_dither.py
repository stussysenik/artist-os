"""
Tests for dithering algorithms.

These tests verify the core dithering logic without any I/O.
Following the hexagonal architecture, the dithering module is pure logic.
"""

import numpy as np
import pytest
from PIL import Image

from artist_os.rendering.dither import (
    apply_dithering,
    quantize_to_levels,
)


class TestApplyDithering:
    """Tests for the apply_dithering function."""

    def test_floyd_steinberg_produces_binary_output(self):
        """Floyd-Steinberg should produce only black and white pixels."""
        # Create a gray image
        gray = Image.new("L", (100, 100), 128)
        result = apply_dithering(gray, algorithm="floyd_steinberg")

        # Convert to numpy for analysis
        pixels = np.array(result)

        # All pixels should be either 0 or 255
        unique_values = set(pixels.flatten())
        assert unique_values.issubset({0, 255})

    def test_ordered_dither_produces_binary_output(self):
        """Ordered dither should produce only black and white pixels."""
        gray = Image.new("L", (100, 100), 128)
        result = apply_dithering(gray, algorithm="ordered")

        pixels = np.array(result)
        unique_values = set(pixels.flatten())
        assert unique_values.issubset({0, 255})

    def test_threshold_dither_produces_binary_output(self):
        """Simple threshold should produce only black and white pixels."""
        gray = Image.new("L", (100, 100), 128)
        result = apply_dithering(gray, algorithm="none")

        pixels = np.array(result)
        unique_values = set(pixels.flatten())
        assert unique_values.issubset({0, 255})

    def test_white_image_stays_white(self):
        """A white image should remain mostly white after dithering."""
        white = Image.new("L", (100, 100), 255)
        result = apply_dithering(white, algorithm="floyd_steinberg")

        pixels = np.array(result)
        white_ratio = np.sum(pixels == 255) / pixels.size

        # Should be >99% white
        assert white_ratio > 0.99

    def test_black_image_stays_black(self):
        """A black image should remain mostly black after dithering."""
        black = Image.new("L", (100, 100), 0)
        result = apply_dithering(black, algorithm="floyd_steinberg")

        pixels = np.array(result)
        black_ratio = np.sum(pixels == 0) / pixels.size

        # Should be >99% black
        assert black_ratio > 0.99

    def test_gray_image_has_mixed_pixels(self):
        """A mid-gray image should have roughly 50% black and white."""
        gray = Image.new("L", (100, 100), 128)
        result = apply_dithering(gray, algorithm="floyd_steinberg")

        pixels = np.array(result)
        white_ratio = np.sum(pixels == 255) / pixels.size

        # Should be roughly 50% (within 10%)
        assert 0.4 < white_ratio < 0.6

    def test_converts_rgb_to_grayscale(self):
        """Dithering should handle RGB input by converting to grayscale."""
        rgb = Image.new("RGB", (50, 50), (128, 128, 128))
        result = apply_dithering(rgb, algorithm="floyd_steinberg")

        # Should complete without error and produce L mode image
        assert result.mode == "L"

    def test_output_same_size_as_input(self):
        """Output image should have same dimensions as input."""
        sizes = [(100, 100), (200, 150), (50, 300)]

        for size in sizes:
            gray = Image.new("L", size, 128)
            result = apply_dithering(gray, algorithm="floyd_steinberg")
            assert result.size == size


class TestQuantizeToLevels:
    """Tests for grayscale quantization."""

    def test_quantize_to_16_levels(self):
        """Quantizing to 16 levels should produce at most 16 unique values."""
        # Create gradient
        gradient = Image.new("L", (256, 1))
        for x in range(256):
            gradient.putpixel((x, 0), x)

        result = quantize_to_levels(gradient, levels=16)
        pixels = np.array(result)
        unique_values = len(set(pixels.flatten()))

        assert unique_values <= 16

    def test_quantize_to_4_levels(self):
        """Quantizing to 4 levels for 2-bit displays."""
        gradient = Image.new("L", (256, 1))
        for x in range(256):
            gradient.putpixel((x, 0), x)

        result = quantize_to_levels(gradient, levels=4)
        pixels = np.array(result)
        unique_values = len(set(pixels.flatten()))

        assert unique_values <= 4

    def test_quantize_preserves_extreme_values(self):
        """Black and white should map to approximately 0 and 255."""
        # Image with black and white regions
        img = Image.new("L", (100, 100), 255)
        for x in range(50):
            for y in range(100):
                img.putpixel((x, y), 0)

        result = quantize_to_levels(img, levels=16)
        pixels = np.array(result)

        # Left half should be dark (< 32)
        assert np.mean(pixels[:, :50]) < 32

        # Right half should be light (> 223)
        assert np.mean(pixels[:, 50:]) > 223


class TestDitherPerformance:
    """Performance-related tests for dithering."""

    def test_large_image_completes_in_reasonable_time(self):
        """Large images should still complete dithering."""
        # 1024x768 is a common e-ink resolution
        large = Image.new("L", (1024, 768), 128)

        import time

        start = time.time()
        result = apply_dithering(large, algorithm="floyd_steinberg")
        elapsed = time.time() - start

        # Should complete in under 5 seconds
        assert elapsed < 5.0
        assert result.size == (1024, 768)
