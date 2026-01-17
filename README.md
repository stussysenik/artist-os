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

[![Deployed on Vercel](https://img.shields.io/badge/Deployed%20on-Vercel-black?style=for-the-badge&logo=vercel)](https://vercel.com/senik/v0-artist-os-reimagined)
[![Built with v0](https://img.shields.io/badge/Built%20with-v0.app-black?style=for-the-badge)](https://v0.app/chat/odzsuorYOJQ)

## Overview

Artist-OS is a spec-driven, TDD-based project building toward a hackable, right-to-repair e-ink device with custom firmware. The project targets creative professionals (industrial designers, knowledge workers, filmmakers) seeking distraction-free computing.

This monorepo contains:
- **Frontend**: Next.js web prototype (auto-synced with v0.app/Vercel)
- **Backend**: Python FastAPI server with e-ink rendering pipeline

### Philosophy

- **No smooth animations**: E-ink constraints become features, not limitations
- **Local-first**: No cloud required, your data stays with you
- **Right-to-repair**: Open hardware, open software, replaceable components
- **Spec-driven**: Define behavior first, implement second

## Project Structure

```
artist-os/
├── app/                    # Next.js frontend (pages)
├── components/             # React components
├── lib/                    # Frontend utilities
├── public/                 # Static assets
├── styles/                 # CSS
├── src/artist_os/          # Python backend
│   ├── main.py             # FastAPI application
│   ├── config.py           # Configuration management
│   ├── routers/            # API endpoints
│   └── rendering/          # Image rendering pipeline
├── tests/                  # Python test suite
├── spec/                   # Specifications and design docs
├── docs/                   # Documentation
├── notes/                  # Development notes
├── package.json            # Frontend deps (pnpm)
├── pnpm-lock.yaml          # Frontend lockfile
├── pyproject.toml          # Backend deps (uv)
└── uv.lock                 # Backend lockfile
```

## Quick Start

### Frontend (Next.js)

**Prerequisites:** Node.js 18+, pnpm

```bash
# Install dependencies
pnpm install

# Run development server
pnpm dev
```

The frontend will be available at http://localhost:3000

**Live deployment:** [vercel.com/senik/v0-artist-os-reimagined](https://vercel.com/senik/v0-artist-os-reimagined)

### Backend (Python FastAPI)

**Prerequisites:** Python 3.11+, [uv](https://docs.astral.sh/uv/)

```bash
# Install uv (if not already installed)
curl -LsSf https://astral.sh/uv/install.sh | sh

# Install dependencies
uv sync --all-extras

# Run development server
uv run uvicorn artist_os.main:app --reload --host 0.0.0.0 --port 8080

# Or use the CLI entry point
uv run artist-os
```

The backend API will be available at http://localhost:8080

**API Documentation:**
- Swagger UI: http://localhost:8080/docs
- ReDoc: http://localhost:8080/redoc

## Development

### Running Tests (Backend)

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

Backend configuration via environment variables (prefix: `ARTIST_OS_`):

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
