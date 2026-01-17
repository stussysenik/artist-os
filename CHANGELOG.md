# Changelog

All notable changes to Artist-OS will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- Comprehensive documentation suite
  - Quickstart guide for 5-minute setup
  - Vision document explaining project philosophy
  - Architecture deep dive for developers
  - API reference for all endpoints
  - Contributing guide

### Changed
- README updated with monorepo structure and doc links

---

## [0.1.0] - 2025-01-17

### Added

#### Backend (Python/FastAPI)
- **Rendering Pipeline**
  - Text rendering with configurable font sizes
  - PDF page rendering with PyMuPDF
  - EPUB rendering support
  - Floyd-Steinberg dithering for 1-bit output
  - Ordered dithering for speed optimization
  - Device presets (default, Kobo Libra 2, Inkplate 6 MOTION)

- **Kanban Board API**
  - Create/read/update/delete boards
  - Card management with columns (backlog, active, review, done)
  - Fractional indexing for card ordering
  - Move cards between columns with position control

- **Documents API**
  - Library scanning and metadata extraction
  - PDF/EPUB metadata parsing (title, author)
  - Document upload and organization
  - Reading progress tracking

- **Sync Protocol (Phase 1)**
  - Vector clock implementation
  - Pull/push endpoints for change sync
  - Basic conflict detection
  - Device pairing preparation

- **Infrastructure**
  - FastAPI application with CORS support
  - Configuration via environment variables
  - Structured logging
  - Health check endpoints

#### Frontend (Next.js)
- **Web Prototype**
  - Landing page with project vision
  - Philosophy and principles sections
  - Interface mockups
  - Hardware overview
  - Dark/light theme support
  - Deployed on Vercel

#### Specifications
- Use cases document with priority matrix
- UI principles for e-ink constraints
- Hardware requirements specification
- Sync protocol design (CRDT-based)

#### Documentation
- Project README with quick start
- UX friction log template

### Technical Details
- Python 3.11+ with FastAPI
- Next.js 16 with React 19
- Tailwind CSS 4 with Radix UI
- Package management: uv (Python), pnpm (Node.js)
- Test coverage: 53% (backend)

---

## Roadmap

### [0.2.0] - Planned
- Complete PDF/EPUB rendering
- Reading progress persistence
- Full sync protocol with CRDT merge
- Settings persistence
- Improved test coverage (target: 80%)

### [0.3.0] - Planned
- Annotation support (highlights, notes)
- LaTeX document rendering
- Offline-first data layer
- Device discovery (mDNS)

### [1.0.0] - Future
- Stable API
- Embedded Rust port
- Custom hardware integration
- Production-ready sync

---

## Version History

| Version | Date | Highlights |
|---------|------|------------|
| 0.1.0 | 2025-01-17 | Initial release: rendering, kanban, sync |

---

[Unreleased]: https://github.com/stussysenik/artist-os/compare/v0.1.0...HEAD
[0.1.0]: https://github.com/stussysenik/artist-os/releases/tag/v0.1.0
