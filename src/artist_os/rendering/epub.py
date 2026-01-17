"""
EPUB Rendering for E-Ink Displays

Parses EPUB files and renders content as paginated images.
Uses ebooklib for parsing and Pillow for text rendering.
"""

import html
import logging
import re
from pathlib import Path
from typing import Iterator

from PIL import Image, ImageDraw, ImageFont

logger = logging.getLogger(__name__)

# Default font configuration
DEFAULT_FONT_SIZE = 14
LINE_SPACING = 1.4
MARGIN = 20


def get_font(size: int = DEFAULT_FONT_SIZE, bold: bool = False) -> ImageFont.FreeTypeFont:
    """Get a font for text rendering."""
    # Try to use a good system font, fall back to default
    font_paths = [
        "/System/Library/Fonts/Helvetica.ttc",  # macOS
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",  # Linux
        "/usr/share/fonts/TTF/DejaVuSans.ttf",  # Arch Linux
        "C:\\Windows\\Fonts\\arial.ttf",  # Windows
    ]

    for font_path in font_paths:
        try:
            return ImageFont.truetype(font_path, size)
        except (OSError, IOError):
            continue

    # Fall back to default (may be lower quality)
    return ImageFont.load_default()


def strip_html(content: str) -> str:
    """Remove HTML tags and decode entities."""
    # Remove script and style content
    content = re.sub(r"<(script|style)[^>]*>.*?</\1>", "", content, flags=re.DOTALL)
    # Remove HTML tags
    content = re.sub(r"<[^>]+>", " ", content)
    # Decode HTML entities
    content = html.unescape(content)
    # Normalize whitespace
    content = re.sub(r"\s+", " ", content)
    return content.strip()


def wrap_text(
    text: str,
    font: ImageFont.FreeTypeFont,
    max_width: int,
) -> list[str]:
    """Wrap text to fit within a maximum width."""
    words = text.split()
    lines: list[str] = []
    current_line: list[str] = []

    for word in words:
        test_line = " ".join(current_line + [word])
        bbox = font.getbbox(test_line)
        width = bbox[2] - bbox[0]

        if width <= max_width:
            current_line.append(word)
        else:
            if current_line:
                lines.append(" ".join(current_line))
            current_line = [word]

    if current_line:
        lines.append(" ".join(current_line))

    return lines


def paginate_text(
    text: str,
    width: int,
    height: int,
    font_size: int = DEFAULT_FONT_SIZE,
    margin: int = MARGIN,
) -> Iterator[list[str]]:
    """
    Split text into pages that fit the given dimensions.

    Yields lists of lines for each page.
    """
    font = get_font(font_size)
    line_height = int(font_size * LINE_SPACING)
    content_width = width - (2 * margin)
    content_height = height - (2 * margin)
    lines_per_page = content_height // line_height

    # Wrap all text
    wrapped_lines = wrap_text(text, font, content_width)

    # Paginate
    for i in range(0, len(wrapped_lines), lines_per_page):
        yield wrapped_lines[i : i + lines_per_page]


def render_epub_page(
    epub_path: Path,
    page: int = 1,
    width: int = 800,
    height: int = 600,
    font_size: int = DEFAULT_FONT_SIZE,
    margin: int = MARGIN,
) -> Image.Image:
    """
    Render a page from an EPUB as a PIL Image.

    Note: EPUB "pages" are calculated based on the content
    fitting within the display dimensions. The same content
    may span different numbers of pages at different sizes.

    Args:
        epub_path: Path to the EPUB file
        page: Page number (1-indexed)
        width: Target width in pixels
        height: Target height in pixels
        font_size: Font size in points
        margin: Page margin in pixels

    Returns:
        Grayscale PIL Image of the rendered page
    """
    import ebooklib
    from ebooklib import epub

    book = epub.read_epub(str(epub_path))

    # Extract all text content
    all_text = []
    for item in book.get_items():
        if item.get_type() == ebooklib.ITEM_DOCUMENT:
            content = item.get_content().decode("utf-8", errors="ignore")
            text = strip_html(content)
            if text:
                all_text.append(text)

    full_text = "\n\n".join(all_text)

    # Paginate
    pages = list(paginate_text(full_text, width, height, font_size, margin))

    if page < 1 or page > len(pages):
        raise ValueError(f"Page {page} out of range (1-{len(pages)})")

    lines = pages[page - 1]

    # Render the page
    return render_text_to_image(
        lines,
        width=width,
        height=height,
        font_size=font_size,
        margin=margin,
    )


def render_text_to_image(
    lines: list[str],
    width: int,
    height: int,
    font_size: int = DEFAULT_FONT_SIZE,
    margin: int = MARGIN,
) -> Image.Image:
    """Render lines of text to an image."""
    # Create white background
    image = Image.new("L", (width, height), 255)
    draw = ImageDraw.Draw(image)
    font = get_font(font_size)
    line_height = int(font_size * LINE_SPACING)

    y = margin
    for line in lines:
        draw.text((margin, y), line, font=font, fill=0)
        y += line_height

    return image


def get_epub_info(epub_path: Path) -> dict:
    """
    Get metadata from an EPUB file.

    Returns:
        Dictionary with title, author, page_count (estimated), etc.
    """
    import ebooklib
    from ebooklib import epub

    book = epub.read_epub(str(epub_path))

    # Extract metadata
    title = book.get_metadata("DC", "title")
    author = book.get_metadata("DC", "creator")
    language = book.get_metadata("DC", "language")
    identifier = book.get_metadata("DC", "identifier")

    # Count chapters/items
    item_count = sum(
        1 for item in book.get_items() if item.get_type() == ebooklib.ITEM_DOCUMENT
    )

    return {
        "title": title[0][0] if title else "",
        "author": author[0][0] if author else "",
        "language": language[0][0] if language else "",
        "identifier": identifier[0][0] if identifier else "",
        "chapter_count": item_count,
    }


def get_epub_page_count(
    epub_path: Path,
    width: int = 800,
    height: int = 600,
    font_size: int = DEFAULT_FONT_SIZE,
) -> int:
    """
    Estimate the number of pages for given display dimensions.

    This is computed by extracting and paginating all text.
    """
    import ebooklib
    from ebooklib import epub

    book = epub.read_epub(str(epub_path))

    all_text = []
    for item in book.get_items():
        if item.get_type() == ebooklib.ITEM_DOCUMENT:
            content = item.get_content().decode("utf-8", errors="ignore")
            text = strip_html(content)
            if text:
                all_text.append(text)

    full_text = "\n\n".join(all_text)
    pages = list(paginate_text(full_text, width, height, font_size))
    return len(pages)
