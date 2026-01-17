# Documentation Guide

> Find what you need in 5 minutes or less.

---

## I have 5 minutes

| Goal | Read This |
|------|-----------|
| **Get it running** | [Quickstart](docs/QUICKSTART.md) |
| **Understand the project** | [README](README.md) |
| **See current status** | [Progress](PROGRESS.md) |

---

## I have 30 minutes

### For Users
1. [Quickstart](docs/QUICKSTART.md) - Setup and first run
2. [Vision](docs/VISION.md) - Why this project exists
3. [API Reference](docs/API.md) - All endpoints

### For Contributors
1. [Contributing Guide](docs/CONTRIBUTING.md) - How to help
2. [Architecture](docs/ARCHITECTURE.md) - How it works
3. [Changelog](CHANGELOG.md) - What's changed

---

## I want to go deep

### Specifications
| Spec | Description |
|------|-------------|
| [Use Cases](spec/use-cases.md) | User stories and priorities |
| [UI Principles](spec/ui-principles.md) | E-ink design patterns |
| [Hardware Requirements](spec/hardware-requirements.md) | Device specs |
| [Sync Protocol](spec/sync-protocol.md) | Local-first sync design |

### Development Notes
| Doc | Purpose |
|-----|---------|
| [UX Friction Log](notes/ux-friction.md) | Record usability issues |
| [OpenSpec](openspec/AGENTS.md) | Spec-driven workflow |

---

## Quick Reference

### Commands

```bash
# Backend
uv run artist-os          # Start server
uv run pytest             # Run tests
uv run pytest --cov       # With coverage

# Frontend
pnpm dev                  # Start dev server
pnpm build                # Build for production

# Code Quality
uv run ruff check src/    # Lint Python
uv run mypy src/          # Type check
```

### URLs

| What | Where |
|------|-------|
| Backend API | http://localhost:8080 |
| API Docs | http://localhost:8080/docs |
| Frontend | http://localhost:3000 |
| Production | [Vercel](https://vercel.com/senik/v0-artist-os-reimagined) |

### Project Structure

```
artist-os/
├── README.md          # Project overview
├── DOCS.md            # You are here
├── PROGRESS.md        # Current status
├── CHANGELOG.md       # Version history
├── docs/              # Full documentation
├── spec/              # Design specifications
├── src/artist_os/     # Python backend
├── app/               # Next.js frontend
└── tests/             # Test suite
```

---

## Still lost?

1. **Search the codebase**: Most answers are in the code
2. **Check the specs**: Requirements are defined first
3. **Open an issue**: [GitHub Issues](https://github.com/stussysenik/artist-os/issues)

---

*"Lo-fi computing for focused minds"*
