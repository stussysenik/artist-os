"""
PDF Rendering for E-Ink Displays

Uses PyMuPDF (fitz) for high-quality PDF rendering.
Optimized for e-ink with grayscale output and configurable DPI.
"""

import logging
from pathlib import Path

from PIL import Image

logger = logging.getLogger(__name__)


def render_pdf_page(
    pdf_path: Path,
    page: int = 0,
    width: int = 800,
    height: int = 600,
    dpi: int = 200,
) -> Image.Image:
    """
    Render a single page from a PDF as a PIL Image.

    Args:
        pdf_path: Path to the PDF file
        page: Page number (0-indexed)
        width: Target width in pixels
        height: Target height in pixels
        dpi: Rendering DPI (higher = better quality, slower)

    Returns:
        Grayscale PIL Image of the rendered page
    """
    import fitz  # PyMuPDF

    doc = fitz.open(pdf_path)

    if page < 0 or page >= len(doc):
        doc.close()
        raise ValueError(f"Page {page} out of range (0-{len(doc) - 1})")

    pdf_page = doc[page]

    # Calculate zoom factor to fit the target dimensions
    page_rect = pdf_page.rect
    page_width = page_rect.width
    page_height = page_rect.height

    # Calculate scale to fit while maintaining aspect ratio
    scale_x = width / page_width
    scale_y = height / page_height
    scale = min(scale_x, scale_y)

    # Adjust for DPI
    zoom = scale * (dpi / 72.0)  # PDF is 72 DPI by default

    # Create transformation matrix
    mat = fitz.Matrix(zoom, zoom)

    # Render page to pixmap
    pix = pdf_page.get_pixmap(matrix=mat, colorspace=fitz.csGRAY)

    # Convert to PIL Image
    img = Image.frombytes("L", [pix.width, pix.height], pix.samples)

    # Resize to exact target dimensions if needed
    if img.size != (width, height):
        # Center the content with white padding
        final = Image.new("L", (width, height), 255)
        x = (width - img.width) // 2
        y = (height - img.height) // 2
        final.paste(img, (x, y))
        img = final

    doc.close()
    return img


def get_pdf_info(pdf_path: Path) -> dict:
    """
    Get metadata and page count from a PDF.

    Returns:
        Dictionary with title, author, page_count, etc.
    """
    import fitz

    doc = fitz.open(pdf_path)
    metadata = doc.metadata

    info = {
        "page_count": len(doc),
        "title": metadata.get("title", ""),
        "author": metadata.get("author", ""),
        "subject": metadata.get("subject", ""),
        "creator": metadata.get("creator", ""),
        "producer": metadata.get("producer", ""),
        "creation_date": metadata.get("creationDate", ""),
        "modification_date": metadata.get("modDate", ""),
    }

    doc.close()
    return info


def render_pdf_thumbnail(
    pdf_path: Path,
    width: int = 200,
    height: int = 300,
) -> Image.Image:
    """
    Render a thumbnail of the first page.

    Uses lower DPI for faster rendering.
    """
    return render_pdf_page(pdf_path, page=0, width=width, height=height, dpi=72)


def extract_pdf_text(pdf_path: Path, page: int = 0) -> str:
    """
    Extract text content from a PDF page.

    Useful for search and indexing.
    """
    import fitz

    doc = fitz.open(pdf_path)

    if page < 0 or page >= len(doc):
        doc.close()
        raise ValueError(f"Page {page} out of range")

    text = doc[page].get_text()
    doc.close()
    return text
