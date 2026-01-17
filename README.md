# Artist-OS

Lo-fi e-ink device server for distraction-free computing.

```
    ┌─────────────────────────────────────────┐
    │                                         │
    │     A R T I S T - O S                   │
    │                                         │
    │     Lo-fi computing for focused minds   │
    │                                         │
    └─────────────────────────────────────────┘
```

## Overview

Artist-OS is a spec-driven, TDD-based project building toward a hackable, right-to-repair e-ink device with custom firmware. The project targets creative professionals (industrial designers, knowledge workers, filmmakers) seeking distraction-free computing.

### Philosophy

- **No smooth animations**: E-ink constraints become features, not limitations
- **Local-first**: No cloud required, your data stays with you
- **Right-to-repair**: Open hardware, open software, replaceable components
- **Spec-driven**: Define behavior first, implement second

## Project Structure

```
artist-os/
├── spec/                    # Specifications and design docs
│   ├── use-cases.md         # User stories and use cases
│   ├── ui-principles.md     # UI/UX design principles
│   ├── hardware-requirements.md
│   └── sync-protocol.md     # Local-first sync protocol
├── src/artist_os/           # Python server (Phase 1)
│   ├── main.py              # FastAPI application
│   ├── config.py            # Configuration management
│   ├── routers/             # API endpoints
│   │   ├── render.py        # Rendering endpoints
│   │   ├── documents.py     # Document management
│   │   ├── kanban.py        # Kanban board API
│   │   └── sync.py          # Sync protocol
│   └── rendering/           # Image rendering pipeline
│       ├── dither.py        # Dithering algorithms
│       ├── pdf.py           # PDF rendering
│       ├── epub.py          # EPUB rendering
│       ├── text.py          # Text rendering
│       └── kanban.py        # Kanban board rendering
├── tests/                   # Test suite
│   ├── unit/                # Pure logic tests
│   └── integration/         # API integration tests
├── notes/                   # Development notes
│   └── ux-friction.md       # UX friction tracking
└── docs/                    # Documentation
```

## Quick Start

### Prerequisites

- Python 3.11+
- [uv](https://docs.astral.sh/uv/) (fast Python package manager)

### Installation

```bash
# Install uv (if not already installed)
curl -LsSf https://astral.sh/uv/install.sh | sh

# Clone the repository
git clone <repo-url>
cd artist-os

# Install dependencies (creates .venv automatically)
uv sync --all-extras
```

### Running the Server

```bash
# Development mode with auto-reload
uv run uvicorn artist_os.main:app --reload --host 0.0.0.0 --port 8080

# Or use the CLI entry point
uv run artist-os
```

The server will be available at http://localhost:8080

### API Documentation

Once running, visit:
- Swagger UI: http://localhost:8080/docs
- ReDoc: http://localhost:8080/redoc

## Development

### Running Tests

```bash
# Run all tests
uv run pytest

# Run with coverage
uv run pytest --cov=artist_os --cov-report=html

# Run only unit tests
uv run pytest tests/unit/

# Run only integration tests
uv run pytest tests/integration/
```

### Code Quality

```bash
# Lint with ruff
uv run ruff check src/

# Type check with mypy
uv run mypy src/
```

## Architecture

Artist-OS follows a hexagonal (ports & adapters) architecture:

```
┌────────────────────────────────────────────────────────────┐
│                       ADAPTERS                             │
│   ┌────────────┐  ┌────────────┐  ┌────────────┐          │
│   │  E-Ink     │  │   HTTP     │  │   File     │          │
│   │  Display   │  │   API      │  │   System   │          │
│   └─────┬──────┘  └─────┬──────┘  └─────┬──────┘          │
│         │               │               │                  │
│         └───────────────┴───────────────┘                  │
│                         │                                  │
│                    PORTS (Interfaces)                      │
│                         │                                  │
│         ┌───────────────────────────────┐                  │
│         │         PURE CORE             │                  │
│         │   Rendering, Sync, State      │                  │
│         │   No I/O, Fully Testable      │                  │
│         └───────────────────────────────┘                  │
└────────────────────────────────────────────────────────────┘
```

### Key Principles

1. **Pure Core**: Business logic has no side effects, fully testable
2. **Spec-Driven**: Behavior defined in specs before implementation
3. **TDD**: Tests written first, then implementation
4. **Local-First**: Works offline, sync is optional

## Hardware Targets

### Phase 1: Development

- **Kobo Libra 2** + KOReader: Daily driver for UX validation
- **Open Book Touch**: Embedded learning platform

### Phase 2: Custom Hardware

- **Inkplate 6 MOTION**: Base platform for custom build
- Custom enclosure with frontlight and waterproofing

## API Examples

### Render Text

```bash
curl "http://localhost:8080/render/text?text=Hello%20World&device=default"
```

### Create Kanban Board

```bash
curl -X POST "http://localhost:8080/api/kanban/boards?name=My%20Project"
```

### Sync Status

```bash
curl "http://localhost:8080/sync/status"
```

## Configuration

Configuration via environment variables (prefix: `ARTIST_OS_`):

| Variable | Default | Description |
|----------|---------|-------------|
| `ARTIST_OS_HOST` | `0.0.0.0` | Server host |
| `ARTIST_OS_PORT` | `8080` | Server port |
| `ARTIST_OS_DEBUG` | `false` | Debug mode |
| `ARTIST_OS_LIBRARY_PATH` | `~/artist-os-library` | Document library path |
| `ARTIST_OS_CACHE_PATH` | `~/.cache/artist-os` | Cache directory |
| `ARTIST_OS_DISPLAY_WIDTH` | `800` | Default display width |
| `ARTIST_OS_DISPLAY_HEIGHT` | `600` | Default display height |

## Contributing

1. Read the specs in `/spec` first
2. Write tests before implementation
3. Follow the UI principles (no smooth animations!)
4. Update UX friction log when testing

## License

MIT License - See LICENSE file

## Resources

### Inspiration

- [Playbit](https://playb.it) - rsms's computing philosophy
- [LocalFirst.fm](https://www.localfirst.fm/6) - Local-first software

### Hardware References

- [Inkplate 6 MOTION](https://www.crowdsupply.com/soldered/inkplate-6-motion)
- [Open Book Touch](https://www.crowdsupply.com/the-open-book/the-open-book)
- [KOReader](https://github.com/koreader/koreader)

### Architecture

- [Hexagonal Architecture](https://en.wikipedia.org/wiki/Hexagonal_architecture_(software))
- [TDD for Embedded C](https://pragprog.com/titles/jgade/test-driven-development-for-embedded-c/)
