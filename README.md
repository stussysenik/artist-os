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

---

## Documentation

| Document | Description |
|----------|-------------|
| **[DOCS.md](DOCS.md)** | Find what you need in 5 minutes |
| **[PROGRESS.md](PROGRESS.md)** | Current project status |
| **[Quickstart](docs/QUICKSTART.md)** | Get running in 5 minutes |
| **[Vision](docs/VISION.md)** | Why we're building this |
| **[Architecture](docs/ARCHITECTURE.md)** | Technical deep dive |
| **[API Reference](docs/API.md)** | Backend API documentation |
| **[Contributing](docs/CONTRIBUTING.md)** | How to contribute |
| **[Changelog](CHANGELOG.md)** | Version history |

### Specifications

| Spec | Description |
|------|-------------|
| [Use Cases](spec/use-cases.md) | User stories and requirements |
| [UI Principles](spec/ui-principles.md) | E-ink design patterns |
| [Hardware Requirements](spec/hardware-requirements.md) | Device specifications |
| [Sync Protocol](spec/sync-protocol.md) | Local-first sync design |

---

## Quick Start

### Frontend (Next.js)

```bash
pnpm install && pnpm dev
```
Open http://localhost:3000

### Backend (Python)

```bash
uv sync --all-extras
uv run artist-os
```
Open http://localhost:8080/docs

**Full instructions:** [docs/QUICKSTART.md](docs/QUICKSTART.md)

---

## Project Structure

```
artist-os/
├── app/                    # Next.js frontend (pages)
├── components/             # React components
├── src/artist_os/          # Python backend
│   ├── main.py             # FastAPI application
│   ├── routers/            # API endpoints
│   └── rendering/          # E-ink image pipeline
├── tests/                  # Python test suite
├── spec/                   # Design specifications
├── docs/                   # Documentation
├── package.json            # Frontend deps (pnpm)
└── pyproject.toml          # Backend deps (uv)
```

---

## Architecture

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

**Full details:** [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md)

---

## API Examples

```bash
# Render text as e-ink image
curl "http://localhost:8080/render/text?text=Hello%20World"

# Create a kanban board
curl -X POST "http://localhost:8080/api/kanban/boards?name=My%20Project"

# Check sync status
curl "http://localhost:8080/sync/status"
```

**Full API reference:** [docs/API.md](docs/API.md)

---

## Hardware Targets

| Phase | Device | Purpose |
|-------|--------|---------|
| 1 | Kobo Libra 2 + KOReader | Daily driver, UX validation |
| 2 | Open Book Touch | Embedded development |
| 3 | Inkplate 6 MOTION | Custom hardware build |

**Full requirements:** [spec/hardware-requirements.md](spec/hardware-requirements.md)

---

## Development

### Tests

```bash
uv run pytest                              # All tests
uv run pytest --cov=artist_os              # With coverage
uv run pytest tests/unit/ -v               # Unit tests only
```

### Code Quality

```bash
uv run ruff check src/                     # Lint
uv run mypy src/                           # Type check
```

---

## Configuration

| Variable | Default | Description |
|----------|---------|-------------|
| `ARTIST_OS_HOST` | `0.0.0.0` | Server host |
| `ARTIST_OS_PORT` | `8080` | Server port |
| `ARTIST_OS_DEBUG` | `false` | Debug mode |
| `ARTIST_OS_LIBRARY_PATH` | `~/artist-os-library` | Document library |
| `ARTIST_OS_DISPLAY_WIDTH` | `800` | Default render width |
| `ARTIST_OS_DISPLAY_HEIGHT` | `600` | Default render height |

---

## Contributing

We welcome contributions! See [docs/CONTRIBUTING.md](docs/CONTRIBUTING.md) for guidelines.

**Quick checklist:**
1. Read the [specs](spec/) first
2. Write tests before implementation
3. Follow [UI principles](spec/ui-principles.md) (no smooth animations!)
4. Update [UX friction log](notes/ux-friction.md) when testing

---

## Resources

### Inspiration

- [Playbit](https://playb.it) - rsms's computing philosophy
- [LocalFirst.fm](https://www.localfirst.fm/6) - Local-first software principles

### Hardware References

- [Inkplate 6 MOTION](https://www.crowdsupply.com/soldered/inkplate-6-motion) - Open e-ink platform
- [Open Book Touch](https://www.crowdsupply.com/the-open-book/the-open-book) - Open source reader
- [KOReader](https://github.com/koreader/koreader) - Document viewer for e-ink

### Architecture

- [Hexagonal Architecture](https://en.wikipedia.org/wiki/Hexagonal_architecture_(software)) - Ports & adapters
- [Local-First Software](https://www.inkandswitch.com/local-first/) - Ink & Switch principles

---

## License

MIT License - See [LICENSE](LICENSE) file

---

*"The best interface is the one that disappears."*
