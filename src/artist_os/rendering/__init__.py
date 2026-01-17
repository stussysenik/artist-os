"""
Artist-OS Rendering Package

Provides rendering pipelines optimized for e-ink displays:
- PDF rendering via PyMuPDF
- EPUB rendering via ebooklib + custom text layout
- Kanban board rendering
- Plain text rendering
- Dithering algorithms for 1-bit displays
"""

from artist_os.rendering.dither import apply_dithering
from artist_os.rendering.epub import render_epub_page
from artist_os.rendering.kanban import render_kanban_board
from artist_os.rendering.pdf import render_pdf_page
from artist_os.rendering.text import render_text_page

__all__ = [
    "apply_dithering",
    "render_epub_page",
    "render_kanban_board",
    "render_pdf_page",
    "render_text_page",
]
