"""
Documents Router

API endpoints for managing the document library.
"""

import hashlib
import logging
from datetime import datetime
from pathlib import Path
from typing import Literal

from fastapi import APIRouter, File, HTTPException, Query, UploadFile
from pydantic import BaseModel

from artist_os.config import settings

logger = logging.getLogger(__name__)

router = APIRouter()


class DocumentMetadata(BaseModel):
    """Document metadata model."""

    id: str
    filename: str
    path: str
    format: str
    size_bytes: int
    checksum: str
    title: str | None = None
    author: str | None = None
    created_at: datetime
    modified_at: datetime


class DocumentListResponse(BaseModel):
    """Response model for document listing."""

    documents: list[DocumentMetadata]
    total: int
    page: int
    page_size: int


class ReadingProgress(BaseModel):
    """Reading progress for a document."""

    document_id: str
    position_type: Literal["page", "percent", "cfi"]
    position_value: str | int
    last_read_at: datetime


def get_document_metadata(path: Path) -> DocumentMetadata:
    """Extract metadata from a document file."""
    stat = path.stat()
    relative_path = path.relative_to(settings.library_path)

    # Compute checksum (first 64KB for speed)
    with open(path, "rb") as f:
        checksum = hashlib.sha256(f.read(65536)).hexdigest()[:16]

    doc_id = hashlib.sha256(str(relative_path).encode()).hexdigest()[:12]

    # Try to extract title/author from file
    title = None
    author = None
    suffix = path.suffix.lower()

    if suffix == ".pdf":
        try:
            import fitz

            doc = fitz.open(path)
            metadata = doc.metadata
            title = metadata.get("title") or None
            author = metadata.get("author") or None
            doc.close()
        except Exception:
            pass
    elif suffix == ".epub":
        try:
            import ebooklib
            from ebooklib import epub

            book = epub.read_epub(str(path))
            title = book.get_metadata("DC", "title")
            if title:
                title = title[0][0]
            author = book.get_metadata("DC", "creator")
            if author:
                author = author[0][0]
        except Exception:
            pass

    return DocumentMetadata(
        id=doc_id,
        filename=path.name,
        path=str(relative_path),
        format=suffix.lstrip("."),
        size_bytes=stat.st_size,
        checksum=checksum,
        title=title or path.stem,
        author=author,
        created_at=datetime.fromtimestamp(stat.st_ctime),
        modified_at=datetime.fromtimestamp(stat.st_mtime),
    )


@router.get("/", response_model=DocumentListResponse)
async def list_documents(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    format_filter: str | None = Query(None, description="Filter by format"),
    search: str | None = Query(None, description="Search in filename/title"),
) -> DocumentListResponse:
    """
    List all documents in the library.

    Supports pagination, format filtering, and search.
    """
    library = settings.library_path

    # Collect all supported documents
    documents: list[DocumentMetadata] = []
    supported_formats = {".pdf", ".epub", ".mobi", ".txt", ".md"}

    for path in library.rglob("*"):
        if path.is_file() and path.suffix.lower() in supported_formats:
            # Apply format filter
            if format_filter and path.suffix.lower() != f".{format_filter}":
                continue

            try:
                meta = get_document_metadata(path)

                # Apply search filter
                if search:
                    search_lower = search.lower()
                    if (
                        search_lower not in meta.filename.lower()
                        and search_lower not in (meta.title or "").lower()
                    ):
                        continue

                documents.append(meta)
            except Exception as e:
                logger.warning(f"Failed to read metadata for {path}: {e}")

    # Sort by modified date, newest first
    documents.sort(key=lambda d: d.modified_at, reverse=True)

    # Paginate
    total = len(documents)
    start = (page - 1) * page_size
    end = start + page_size
    page_docs = documents[start:end]

    return DocumentListResponse(
        documents=page_docs,
        total=total,
        page=page,
        page_size=page_size,
    )


@router.get("/{doc_id}", response_model=DocumentMetadata)
async def get_document(doc_id: str) -> DocumentMetadata:
    """Get metadata for a specific document."""
    library = settings.library_path

    for path in library.rglob("*"):
        if path.is_file():
            meta = get_document_metadata(path)
            if meta.id == doc_id:
                return meta

    raise HTTPException(status_code=404, detail="Document not found")


@router.post("/upload")
async def upload_document(
    file: UploadFile = File(...),
    folder: str = Query("", description="Subfolder in library"),
) -> DocumentMetadata:
    """
    Upload a new document to the library.
    """
    if not file.filename:
        raise HTTPException(status_code=400, detail="Filename required")

    # Validate format
    suffix = Path(file.filename).suffix.lower()
    supported = {".pdf", ".epub", ".mobi", ".txt", ".md"}
    if suffix not in supported:
        raise HTTPException(
            status_code=400, detail=f"Unsupported format. Allowed: {supported}"
        )

    # Determine destination
    dest_folder = settings.library_path / folder
    dest_folder.mkdir(parents=True, exist_ok=True)
    dest_path = dest_folder / file.filename

    # Check for conflicts
    if dest_path.exists():
        raise HTTPException(status_code=409, detail="File already exists")

    # Save file
    try:
        content = await file.read()
        with open(dest_path, "wb") as f:
            f.write(content)
    except Exception as e:
        logger.exception("Failed to save uploaded file")
        raise HTTPException(status_code=500, detail=str(e))

    return get_document_metadata(dest_path)


@router.delete("/{doc_id}")
async def delete_document(doc_id: str) -> dict[str, str]:
    """Delete a document from the library."""
    library = settings.library_path

    for path in library.rglob("*"):
        if path.is_file():
            meta = get_document_metadata(path)
            if meta.id == doc_id:
                path.unlink()
                return {"status": "deleted", "id": doc_id}

    raise HTTPException(status_code=404, detail="Document not found")


@router.get("/{doc_id}/progress", response_model=ReadingProgress | None)
async def get_reading_progress(doc_id: str) -> ReadingProgress | None:
    """Get reading progress for a document."""
    # TODO: Implement progress storage (SQLite)
    # For now, return None (no saved progress)
    return None


@router.post("/{doc_id}/progress")
async def update_reading_progress(
    doc_id: str,
    progress: ReadingProgress,
) -> dict[str, str]:
    """Update reading progress for a document."""
    # TODO: Implement progress storage (SQLite)
    # For now, acknowledge but don't persist
    return {"status": "saved", "document_id": doc_id}
