# Quickstart Guide

Get Artist-OS running in 5 minutes.

## Prerequisites

**For Frontend (Web Prototype):**
- Node.js 18+
- pnpm (`npm install -g pnpm`)

**For Backend (Python Server):**
- Python 3.11+
- [uv](https://docs.astral.sh/uv/) (recommended) or pip

## Option 1: Run the Web Prototype

The web prototype is a Next.js landing page showcasing the Artist-OS vision.

```bash
# Clone the repo
git clone https://github.com/stussysenik/artist-os.git
cd artist-os

# Install dependencies
pnpm install

# Start development server
pnpm dev
```

Open http://localhost:3000 in your browser.

**Live version:** [vercel.com/senik/v0-artist-os-reimagined](https://vercel.com/senik/v0-artist-os-reimagined)

---

## Option 2: Run the Backend Server

The Python backend is the core of Artist-OS - it handles document rendering, kanban boards, and the sync protocol.

### Using uv (Recommended)

```bash
# Install uv if you haven't
curl -LsSf https://astral.sh/uv/install.sh | sh

# Clone and enter the repo
git clone https://github.com/stussysenik/artist-os.git
cd artist-os

# Install dependencies (creates .venv automatically)
uv sync --all-extras

# Start the server
uv run artist-os
```

### Using pip (Alternative)

```bash
# Clone and enter the repo
git clone https://github.com/stussysenik/artist-os.git
cd artist-os

# Create virtual environment
python -m venv .venv
source .venv/bin/activate  # or .venv\Scripts\activate on Windows

# Install dependencies
pip install -e ".[dev]"

# Start the server
python -m artist_os.main
```

The server runs at http://localhost:8080

---

## Explore the API

Once the backend is running:

| URL | Description |
|-----|-------------|
| http://localhost:8080 | Health check |
| http://localhost:8080/docs | Swagger UI (interactive API docs) |
| http://localhost:8080/redoc | ReDoc (alternative API docs) |

### Quick API Test

```bash
# Health check
curl http://localhost:8080/health

# Render text as 1-bit image
curl "http://localhost:8080/render/text?text=Hello%20Artist-OS&device=default"

# Get sync status
curl http://localhost:8080/sync/status

# Create a kanban board
curl -X POST "http://localhost:8080/api/kanban/boards?name=My%20Project"
```

---

## Run Tests

```bash
# Using uv
uv run pytest

# With coverage
uv run pytest --cov=artist_os --cov-report=html

# Just unit tests
uv run pytest tests/unit/

# Just integration tests
uv run pytest tests/integration/
```

---

## Project Structure (Quick Reference)

```
artist-os/
├── app/                    # Next.js frontend pages
├── components/             # React components
├── src/artist_os/          # Python backend
│   ├── main.py             # FastAPI entry point
│   ├── routers/            # API endpoints
│   │   ├── render.py       # /render/* - Image rendering
│   │   ├── documents.py    # /api/documents/* - Document management
│   │   ├── kanban.py       # /api/kanban/* - Kanban boards
│   │   └── sync.py         # /sync/* - Sync protocol
│   └── rendering/          # E-ink rendering pipeline
│       ├── dither.py       # Dithering algorithms
│       ├── text.py         # Text rendering
│       ├── pdf.py          # PDF rendering
│       └── epub.py         # EPUB rendering
├── tests/                  # Test suite
├── spec/                   # Design specifications
└── docs/                   # Documentation (you are here)
```

---

## What Next?

- **Understand the vision**: Read [VISION.md](./VISION.md)
- **Dive into architecture**: Read [ARCHITECTURE.md](./ARCHITECTURE.md)
- **Explore the API**: Read [API.md](./API.md)
- **Contribute**: Read [CONTRIBUTING.md](./CONTRIBUTING.md)

---

## Troubleshooting

### "command not found: pnpm"
```bash
npm install -g pnpm
```

### "command not found: uv"
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
# Then restart your terminal or run: source ~/.bashrc
```

### Port 8080 already in use
```bash
# Find what's using it
lsof -i :8080

# Or use a different port
uv run uvicorn artist_os.main:app --port 8081
```

### Python version too old
Artist-OS requires Python 3.11+. Check your version:
```bash
python --version
```

If needed, install a newer version via [pyenv](https://github.com/pyenv/pyenv) or your system package manager.
