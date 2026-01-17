"""
Rendering Router

Provides endpoints for rendering documents as e-ink optimized images.
This is the core of the "thin client" architecture - all heavy lifting
happens here, devices just display the resulting images.
"""

import hashlib
import logging
from io import BytesIO
from pathlib import Path
from typing import Literal

from fastapi import APIRouter, HTTPException, Query
from fastapi.responses import Response

from artist_os.config import get_device_config, settings
from artist_os.rendering.dither import apply_dithering
from artist_os.rendering.epub import render_epub_page
from artist_os.rendering.pdf import render_pdf_page

logger = logging.getLogger(__name__)

router = APIRouter()


@router.get("/document")
async def render_document(
    path: str = Query(..., description="Path to document relative to library"),
    page: int = Query(1, ge=1, description="Page number (1-indexed)"),
    device: str = Query("default", description="Target device preset"),
    mode: Literal["1bit", "4bit", "8bit"] = Query("1bit", description="Color depth"),
) -> Response:
    """
    Render a document page as an e-ink optimized image.

    Supports PDF and EPUB formats. Returns a BMP image suitable for
    direct display on e-ink devices.
    """
    # Resolve full path
    doc_path = settings.library_path / path

    if not doc_path.exists():
        raise HTTPException(status_code=404, detail=f"Document not found: {path}")

    # Get device config
    config = get_device_config(device)
    width = config["width"]
    height = config["height"]
    dpi = config["dpi"]

    # Determine format and render
    suffix = doc_path.suffix.lower()

    try:
        if suffix == ".pdf":
            image = render_pdf_page(
                doc_path,
                page=page - 1,  # pymupdf is 0-indexed
                width=width,
                height=height,
                dpi=dpi,
            )
        elif suffix in (".epub", ".mobi"):
            image = render_epub_page(
                doc_path,
                page=page,
                width=width,
                height=height,
            )
        else:
            raise HTTPException(
                status_code=400, detail=f"Unsupported format: {suffix}"
            )
    except Exception as e:
        logger.exception(f"Failed to render {path} page {page}")
        raise HTTPException(status_code=500, detail=str(e))

    # Apply dithering for e-ink display
    if mode == "1bit":
        image = apply_dithering(image, algorithm="floyd_steinberg")
        image = image.convert("1")
    elif mode == "4bit":
        image = image.convert("L")
        image = image.quantize(colors=16)
    else:
        image = image.convert("L")

    # Convert to BMP for e-ink devices
    buffer = BytesIO()
    image.save(buffer, format="BMP")
    buffer.seek(0)

    # Generate ETag for caching
    content = buffer.getvalue()
    etag = hashlib.md5(content).hexdigest()

    return Response(
        content=content,
        media_type="image/bmp",
        headers={
            "ETag": etag,
            "Cache-Control": "public, max-age=3600",
            "X-Page": str(page),
            "X-Device": device,
        },
    )


@router.get("/kanban")
async def render_kanban(
    board_id: str = Query(..., description="Kanban board ID"),
    device: str = Query("default", description="Target device preset"),
    mode: Literal["1bit", "4bit"] = Query("1bit", description="Color depth"),
) -> Response:
    """
    Render a kanban board as an e-ink optimized image.
    """
    from artist_os.rendering.kanban import render_kanban_board

    config = get_device_config(device)

    try:
        image = render_kanban_board(
            board_id=board_id,
            width=config["width"],
            height=config["height"],
        )
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail=f"Board not found: {board_id}")
    except Exception as e:
        logger.exception(f"Failed to render kanban board {board_id}")
        raise HTTPException(status_code=500, detail=str(e))

    # Apply dithering
    if mode == "1bit":
        image = apply_dithering(image, algorithm="floyd_steinberg")
        image = image.convert("1")
    else:
        image = image.convert("L").quantize(colors=16)

    buffer = BytesIO()
    image.save(buffer, format="BMP")
    buffer.seek(0)

    return Response(
        content=buffer.getvalue(),
        media_type="image/bmp",
    )


@router.get("/text")
async def render_text(
    text: str = Query(..., description="Text content to render"),
    device: str = Query("default", description="Target device preset"),
    font_size: int = Query(14, ge=8, le=48, description="Font size in points"),
    title: str | None = Query(None, description="Optional title"),
) -> Response:
    """
    Render plain text as an e-ink optimized image.

    Useful for quick notes, notifications, or status displays.
    """
    from artist_os.rendering.text import render_text_page

    config = get_device_config(device)

    image = render_text_page(
        text=text,
        width=config["width"],
        height=config["height"],
        font_size=font_size,
        title=title,
    )

    # Always 1-bit for text
    image = apply_dithering(image, algorithm="floyd_steinberg")
    image = image.convert("1")

    buffer = BytesIO()
    image.save(buffer, format="BMP")
    buffer.seek(0)

    return Response(
        content=buffer.getvalue(),
        media_type="image/bmp",
    )


@router.get("/preview")
async def render_preview(
    path: str = Query(..., description="Path to document"),
    device: str = Query("default", description="Target device preset"),
) -> Response:
    """
    Generate a thumbnail preview of a document.

    Returns a smaller image suitable for library browsing.
    """
    doc_path = settings.library_path / path

    if not doc_path.exists():
        raise HTTPException(status_code=404, detail=f"Document not found: {path}")

    config = get_device_config(device)
    # Preview is 1/4 size
    width = config["width"] // 4
    height = config["height"] // 4

    suffix = doc_path.suffix.lower()

    try:
        if suffix == ".pdf":
            image = render_pdf_page(doc_path, page=0, width=width, height=height)
        elif suffix in (".epub", ".mobi"):
            image = render_epub_page(doc_path, page=1, width=width, height=height)
        else:
            raise HTTPException(status_code=400, detail=f"Unsupported: {suffix}")
    except Exception as e:
        logger.exception(f"Failed to render preview for {path}")
        raise HTTPException(status_code=500, detail=str(e))

    image = image.convert("L")

    buffer = BytesIO()
    image.save(buffer, format="PNG")
    buffer.seek(0)

    return Response(
        content=buffer.getvalue(),
        media_type="image/png",
    )
