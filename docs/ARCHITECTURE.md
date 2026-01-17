# Architecture Deep Dive

This document explains the technical architecture of Artist-OS for developers who want to understand or contribute to the codebase.

## Overview

Artist-OS is a **monorepo** containing two main components:

| Component | Stack | Purpose |
|-----------|-------|---------|
| Web Prototype | Next.js 16, React 19, Tailwind CSS 4 | Landing page, design exploration |
| Python Server | FastAPI, Python 3.11+ | Core backend, rendering pipeline |

```
artist-os/
├── app/, components/, lib/     # Next.js frontend
├── src/artist_os/              # Python backend
├── tests/                      # Python tests
├── spec/                       # Design specifications
└── docs/                       # Documentation
```

## Backend Architecture

### Hexagonal Architecture (Ports & Adapters)

The backend follows hexagonal architecture to keep business logic pure and testable:

```
┌─────────────────────────────────────────────────────────────────────┐
│                           ADAPTERS                                   │
│                                                                      │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐  ┌────────────┐ │
│  │   FastAPI   │  │   SQLite    │  │ File System │  │  E-Ink HW  │ │
│  │   Routers   │  │   Storage   │  │   Access    │  │  (future)  │ │
│  └──────┬──────┘  └──────┬──────┘  └──────┬──────┘  └─────┬──────┘ │
│         │                │                │                │        │
├─────────┴────────────────┴────────────────┴────────────────┴────────┤
│                            PORTS                                     │
│                                                                      │
│  • RenderPort          - Abstract rendering interface                │
│  • StoragePort         - Abstract storage interface                  │
│  • SyncPort            - Abstract sync interface                     │
│                                                                      │
├─────────────────────────────────────────────────────────────────────┤
│                          PURE CORE                                   │
│                                                                      │
│  ┌─────────────────┐  ┌─────────────────┐  ┌─────────────────┐      │
│  │   Rendering     │  │   Sync Logic    │  │   Data Models   │      │
│  │   Algorithms    │  │   (CRDTs)       │  │   (Pydantic)    │      │
│  └─────────────────┘  └─────────────────┘  └─────────────────┘      │
│                                                                      │
│  • No I/O dependencies                                               │
│  • Pure functions                                                    │
│  • Fully testable without mocks                                      │
│                                                                      │
└─────────────────────────────────────────────────────────────────────┘
```

### Directory Structure

```
src/artist_os/
├── __init__.py
├── main.py                 # FastAPI application entry point
├── config.py               # Configuration (env vars, settings)
│
├── core/                   # Pure business logic (no I/O)
│   └── __init__.py
│
├── rendering/              # Rendering pipeline
│   ├── __init__.py
│   ├── dither.py           # Dithering algorithms (Floyd-Steinberg, etc.)
│   ├── text.py             # Text-to-image rendering
│   ├── pdf.py              # PDF rendering
│   ├── epub.py             # EPUB rendering
│   └── kanban.py           # Kanban board rendering
│
├── routers/                # FastAPI route handlers (adapters)
│   ├── __init__.py
│   ├── render.py           # /render/* endpoints
│   ├── documents.py        # /api/documents/* endpoints
│   ├── kanban.py           # /api/kanban/* endpoints
│   └── sync.py             # /sync/* endpoints
│
└── adapters/               # External system adapters
    └── __init__.py
```

### Rendering Pipeline

The rendering pipeline converts content to e-ink optimized images:

```
┌─────────────────────────────────────────────────────────────────────┐
│                      RENDERING PIPELINE                              │
├─────────────────────────────────────────────────────────────────────┤
│                                                                      │
│  INPUT                    PROCESSING                    OUTPUT       │
│                                                                      │
│  ┌──────────┐            ┌──────────┐                ┌──────────┐   │
│  │   Text   │ ──────────▶│  Render  │───────────────▶│  1-bit   │   │
│  │  String  │            │  to PIL  │                │   BMP    │   │
│  └──────────┘            └──────────┘                └──────────┘   │
│                                                                      │
│  ┌──────────┐            ┌──────────┐   ┌─────────┐  ┌──────────┐   │
│  │   PDF    │ ──────────▶│  PyMuPDF │──▶│ Dither  │─▶│ Grayscale│   │
│  │   File   │            │  Render  │   │ (F-S)   │  │   BMP    │   │
│  └──────────┘            └──────────┘   └─────────┘  └──────────┘   │
│                                                                      │
│  ┌──────────┐            ┌──────────┐   ┌─────────┐  ┌──────────┐   │
│  │  EPUB    │ ──────────▶│  HTML    │──▶│ Render  │─▶│  1-bit   │   │
│  │   File   │            │  Parse   │   │ + Dither│  │   BMP    │   │
│  └──────────┘            └──────────┘   └─────────┘  └──────────┘   │
│                                                                      │
└─────────────────────────────────────────────────────────────────────┘
```

#### Dithering Algorithms

E-ink displays have limited grayscale levels. We use dithering to simulate more:

```python
# Available dithering algorithms in rendering/dither.py

def floyd_steinberg_dither(image: Image) -> Image:
    """Error-diffusion dithering for best quality."""

def ordered_dither(image: Image, matrix_size: int = 8) -> Image:
    """Bayer matrix dithering for speed."""

def threshold_dither(image: Image, threshold: int = 128) -> Image:
    """Simple threshold for pure 1-bit output."""
```

#### Device Profiles

Different e-ink devices have different capabilities:

```python
# Device configurations in config.py

DEVICE_PROFILES = {
    "default": {
        "width": 800,
        "height": 600,
        "grayscale_levels": 16,
        "dither_algorithm": "floyd_steinberg",
    },
    "kobo_libra_2": {
        "width": 1264,
        "height": 1680,
        "grayscale_levels": 16,
        "dither_algorithm": "floyd_steinberg",
    },
    "inkplate_6_motion": {
        "width": 1024,
        "height": 758,
        "grayscale_levels": 8,
        "dither_algorithm": "ordered",
    },
}
```

### API Design

All API endpoints follow REST conventions with consistent response formats:

```python
# Standard response wrapper
{
    "success": true,
    "data": { ... },
    "error": null
}

# Error response
{
    "success": false,
    "data": null,
    "error": {
        "code": "DOCUMENT_NOT_FOUND",
        "message": "Document with ID xyz not found"
    }
}
```

#### Router Organization

```
/                           # Root - health check, API info
/health                     # Health check for monitoring

/render/                    # Rendering endpoints
├── text                    # Render text to image
├── document                # Render document page
├── kanban                  # Render kanban board
└── latex                   # Render LaTeX (future)

/api/documents/             # Document management
├── GET    /                # List documents
├── POST   /                # Upload document
├── GET    /{id}            # Get document metadata
├── DELETE /{id}            # Delete document
└── GET    /{id}/page/{n}   # Get rendered page

/api/kanban/                # Kanban board API
├── GET    /boards          # List boards
├── POST   /boards          # Create board
├── GET    /boards/{id}     # Get board with cards
├── POST   /boards/{id}/cards    # Create card
├── PATCH  /cards/{id}      # Update card
└── DELETE /cards/{id}      # Delete card

/sync/                      # Sync protocol
├── GET    /status          # Sync status
├── POST   /pull            # Pull changes from server
├── POST   /push            # Push changes to server
└── POST   /files/upload    # Upload file content
```

## Frontend Architecture

The Next.js frontend is primarily a web prototype for design exploration:

```
app/
├── layout.tsx              # Root layout with theme provider
├── page.tsx                # Landing page
└── globals.css             # Global styles

components/
├── hero-section.tsx        # Landing hero
├── philosophy-section.tsx  # Philosophy section
├── principles-section.tsx  # Core principles
├── interface-section.tsx   # Interface mockups
├── devices-section.tsx     # Hardware section
├── footer.tsx              # Footer
└── theme-provider.tsx      # Dark/light theme
```

### Component Patterns

Components use:
- **shadcn/ui**: Radix UI primitives with Tailwind styling
- **Lucide icons**: Consistent icon library
- **next-themes**: Dark mode support
- **CVA**: Class variance authority for component variants

```tsx
// Example component pattern
import { cn } from "@/lib/utils"
import { cva, type VariantProps } from "class-variance-authority"

const buttonVariants = cva(
  "inline-flex items-center justify-center rounded-md text-sm font-medium",
  {
    variants: {
      variant: {
        default: "bg-primary text-primary-foreground",
        outline: "border border-input bg-background",
      },
      size: {
        default: "h-10 px-4 py-2",
        sm: "h-9 px-3",
      },
    },
    defaultVariants: {
      variant: "default",
      size: "default",
    },
  }
)
```

## Data Models

### Document

```python
from pydantic import BaseModel
from datetime import datetime
from uuid import UUID

class Document(BaseModel):
    id: UUID
    path: str
    filename: str
    format: Literal["epub", "pdf", "txt", "md"]
    size_bytes: int
    checksum_sha256: str

    # Metadata
    title: str | None = None
    author: str | None = None
    created_at: datetime
    modified_at: datetime

    # Reading state
    current_page: int = 0
    total_pages: int = 0
```

### Kanban Card

```python
class KanbanCard(BaseModel):
    id: UUID
    board_id: UUID

    title: str
    description: str | None = None
    tags: list[str] = []

    column: Literal["backlog", "active", "review", "done"]
    sort_order: str  # Fractional index for ordering

    created_at: datetime
    modified_at: datetime
    due_date: datetime | None = None
```

## Sync Protocol

See [spec/sync-protocol.md](../spec/sync-protocol.md) for full specification.

### Key Concepts

1. **Vector Clocks**: Track causality between device changes
2. **CRDTs**: Conflict-free data types for automatic merge
3. **Offline Queue**: Local writes queue until sync available

```
Device A                    Hub                     Device B
   │                         │                         │
   │  1. Make local change   │                         │
   │  ──────────────────────▶│                         │
   │                         │                         │
   │                         │  2. Broadcast change    │
   │                         │  ──────────────────────▶│
   │                         │                         │
   │                         │  3. Device B changes    │
   │                         │  ◀──────────────────────│
   │                         │                         │
   │  4. Pull merged state   │                         │
   │  ◀──────────────────────│                         │
   │                         │                         │
```

## Testing Strategy

### Test Organization

```
tests/
├── conftest.py             # Shared fixtures
├── unit/                   # Pure logic tests (no I/O)
│   ├── test_dither.py      # Dithering algorithm tests
│   └── test_text_rendering.py
└── integration/            # API integration tests
    └── test_api.py         # Full HTTP request tests
```

### Unit Tests

Test pure functions without I/O:

```python
def test_floyd_steinberg_dither_produces_binary_output():
    """Dithered image should only contain 0 and 255 values."""
    input_image = create_gradient_image(100, 100)

    result = floyd_steinberg_dither(input_image)

    pixels = list(result.getdata())
    unique_values = set(pixels)
    assert unique_values.issubset({0, 255})
```

### Integration Tests

Test API endpoints with the TestClient:

```python
from fastapi.testclient import TestClient
from artist_os.main import app

client = TestClient(app)

def test_health_endpoint():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"
```

### Running Tests

```bash
# All tests
uv run pytest

# With coverage
uv run pytest --cov=artist_os --cov-report=html

# Specific test file
uv run pytest tests/unit/test_dither.py -v

# Specific test function
uv run pytest tests/unit/test_dither.py::test_floyd_steinberg_basic -v
```

## Configuration

### Environment Variables

All configuration uses the `ARTIST_OS_` prefix:

| Variable | Default | Description |
|----------|---------|-------------|
| `ARTIST_OS_HOST` | `0.0.0.0` | Server bind host |
| `ARTIST_OS_PORT` | `8080` | Server bind port |
| `ARTIST_OS_DEBUG` | `false` | Enable debug mode |
| `ARTIST_OS_LIBRARY_PATH` | `~/artist-os-library` | Document storage |
| `ARTIST_OS_CACHE_PATH` | `~/.cache/artist-os` | Render cache |
| `ARTIST_OS_DISPLAY_WIDTH` | `800` | Default render width |
| `ARTIST_OS_DISPLAY_HEIGHT` | `600` | Default render height |

### Configuration Loading

```python
# config.py
from pydantic_settings import BaseSettings
from pathlib import Path

class Settings(BaseSettings):
    host: str = "0.0.0.0"
    port: int = 8080
    debug: bool = False

    library_path: Path = Path.home() / "artist-os-library"
    cache_path: Path = Path.home() / ".cache" / "artist-os"

    display_width: int = 800
    display_height: int = 600

    class Config:
        env_prefix = "ARTIST_OS_"

settings = Settings()
```

## Future Architecture

### Rust Migration (Phase 2)

The Python server will be ported to Rust for embedded deployment:

```
┌─────────────────────────────────────────────────────────────────────┐
│                      EMBEDDED ARCHITECTURE                           │
├─────────────────────────────────────────────────────────────────────┤
│                                                                      │
│  ┌─────────────────────────────────────────────────────────────┐    │
│  │                      RUST CORE                               │    │
│  │                                                              │    │
│  │  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐          │    │
│  │  │  Rendering  │  │    Sync     │  │   Storage   │          │    │
│  │  │   (image)   │  │   (crdt)    │  │  (sled db)  │          │    │
│  │  └─────────────┘  └─────────────┘  └─────────────┘          │    │
│  │                                                              │    │
│  └─────────────────────────────────────────────────────────────┘    │
│                              │                                       │
│                              ▼                                       │
│  ┌─────────────────────────────────────────────────────────────┐    │
│  │                    HARDWARE ADAPTERS                         │    │
│  │                                                              │    │
│  │  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐          │    │
│  │  │   E-Ink     │  │    WiFi     │  │   Buttons   │          │    │
│  │  │  (epd-hal)  │  │  (esp-wifi) │  │   (gpio)    │          │    │
│  │  └─────────────┘  └─────────────┘  └─────────────┘          │    │
│  │                                                              │    │
│  └─────────────────────────────────────────────────────────────┘    │
│                                                                      │
└─────────────────────────────────────────────────────────────────────┘
```

## Related Documentation

- [API Reference](./API.md) - Detailed endpoint documentation
- [Sync Protocol Spec](../spec/sync-protocol.md) - Full sync design
- [UI Principles](../spec/ui-principles.md) - Design constraints
- [Hardware Requirements](../spec/hardware-requirements.md) - Device specs
