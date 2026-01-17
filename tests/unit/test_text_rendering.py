"""
Tests for text rendering.

Tests the pure text rendering logic without external dependencies.
"""

import pytest
from PIL import Image

from artist_os.rendering.text import (
    render_notification,
    render_status_bar,
    render_text_page,
    wrap_text,
)


class TestWrapText:
    """Tests for text wrapping logic."""

    def test_short_text_not_wrapped(self):
        """Text shorter than max width should stay on one line."""
        from artist_os.rendering.text import get_font

        font = get_font(12)
        text = "Hello"
        result = wrap_text(text, font, max_width=500)

        assert len(result) == 1
        assert result[0] == "Hello"

    def test_long_text_wrapped(self):
        """Long text should be wrapped to multiple lines."""
        from artist_os.rendering.text import get_font

        font = get_font(12)
        text = "This is a very long piece of text that should definitely be wrapped across multiple lines when rendered"
        result = wrap_text(text, font, max_width=200)

        assert len(result) > 1
        # Each line should fit within width
        for line in result:
            bbox = font.getbbox(line)
            assert bbox[2] - bbox[0] <= 200

    def test_empty_text_returns_empty_list(self):
        """Empty text should return empty list."""
        from artist_os.rendering.text import get_font

        font = get_font(12)
        result = wrap_text("", font, max_width=200)

        assert result == []

    def test_single_long_word(self):
        """A single word longer than max_width should still be returned."""
        from artist_os.rendering.text import get_font

        font = get_font(12)
        text = "Supercalifragilisticexpialidocious"
        result = wrap_text(text, font, max_width=50)

        # Word should be returned even if too long
        assert len(result) >= 1
        assert text in "".join(result)


class TestRenderTextPage:
    """Tests for full page text rendering."""

    def test_renders_correct_size(self):
        """Rendered image should match requested dimensions."""
        image = render_text_page(
            text="Hello World",
            width=800,
            height=600,
        )

        assert image.size == (800, 600)

    def test_renders_grayscale(self):
        """Rendered image should be grayscale."""
        image = render_text_page(
            text="Hello World",
            width=400,
            height=300,
        )

        assert image.mode == "L"

    def test_renders_with_title(self):
        """Rendering with title should not raise errors."""
        image = render_text_page(
            text="Body content here",
            width=400,
            height=300,
            title="My Document",
        )

        assert image.size == (400, 300)

    def test_empty_text_renders_blank_page(self):
        """Empty text should render a mostly white page."""
        import numpy as np

        image = render_text_page(
            text="",
            width=200,
            height=200,
        )

        pixels = np.array(image)
        # Should be mostly white (background)
        assert np.mean(pixels) > 250

    def test_custom_font_size(self):
        """Custom font size should be applied."""
        # Should not raise any errors
        image = render_text_page(
            text="Test text",
            width=400,
            height=300,
            font_size=24,
        )

        assert image.size == (400, 300)


class TestRenderNotification:
    """Tests for notification card rendering."""

    def test_renders_correct_size(self):
        """Notification should match requested size."""
        image = render_notification(
            title="Alert",
            body="Something happened",
            width=300,
            height=200,
        )

        assert image.size == (300, 200)

    def test_renders_with_icon(self):
        """Notification with icon should render without error."""
        image = render_notification(
            title="Warning",
            body="Please check this",
            width=300,
            height=200,
            icon="⚠",
        )

        assert image.size == (300, 200)

    def test_long_body_truncated(self):
        """Long body text should be handled without overflow."""
        long_body = "This is a very long notification body. " * 20
        image = render_notification(
            title="Info",
            body=long_body,
            width=300,
            height=200,
        )

        # Should complete without error
        assert image.size == (300, 200)


class TestRenderStatusBar:
    """Tests for status bar rendering."""

    def test_renders_correct_size(self):
        """Status bar should match requested dimensions."""
        image = render_status_bar(
            items=[("Battery", "85%"), ("WiFi", "On")],
            width=400,
            height=24,
        )

        assert image.size == (400, 24)

    def test_empty_items_renders_blank(self):
        """Empty items list should render blank bar."""
        import numpy as np

        image = render_status_bar(
            items=[],
            width=400,
            height=24,
        )

        assert image.size == (400, 24)
        # Should be mostly white
        assert np.mean(np.array(image)) > 250

    def test_single_item(self):
        """Single item should render correctly."""
        image = render_status_bar(
            items=[("Status", "OK")],
            width=200,
            height=24,
        )

        assert image.size == (200, 24)

    def test_multiple_items(self):
        """Multiple items should be evenly spaced."""
        image = render_status_bar(
            items=[
                ("Battery", "85%"),
                ("WiFi", "On"),
                ("Sync", "Done"),
                ("Time", "14:30"),
            ],
            width=800,
            height=32,
        )

        assert image.size == (800, 32)
