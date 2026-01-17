# Contributing to Artist-OS

Thank you for your interest in contributing to Artist-OS! This guide will help you get started.

## Ways to Contribute

### Code

- **Python (Backend)**: FastAPI server, rendering pipeline, sync protocol
- **TypeScript (Frontend)**: Next.js web prototype, React components
- **Rust (Future)**: Embedded firmware, performance-critical code

### Non-Code

- **Documentation**: Improve docs, write tutorials, fix typos
- **Design**: UI mockups, icon design, e-ink optimized graphics
- **Hardware**: CAD designs, enclosure prototypes, electronics
- **Testing**: Use the software, report bugs, suggest improvements
- **Specifications**: Help refine use cases, UI patterns, protocols

---

## Getting Started

### 1. Fork & Clone

```bash
# Fork on GitHub, then:
git clone https://github.com/YOUR-USERNAME/artist-os.git
cd artist-os
```

### 2. Set Up Development Environment

**Backend (Python):**
```bash
# Install uv
curl -LsSf https://astral.sh/uv/install.sh | sh

# Install dependencies
uv sync --all-extras

# Verify tests pass
uv run pytest
```

**Frontend (Node.js):**
```bash
# Install pnpm
npm install -g pnpm

# Install dependencies
pnpm install

# Start dev server
pnpm dev
```

### 3. Create a Branch

```bash
git checkout -b feature/your-feature-name
# or
git checkout -b fix/bug-description
```

---

## Development Workflow

### Running Tests

```bash
# All tests
uv run pytest

# With coverage
uv run pytest --cov=artist_os --cov-report=html

# Specific test
uv run pytest tests/unit/test_dither.py -v
```

### Code Quality

```bash
# Lint
uv run ruff check src/

# Format (auto-fix)
uv run ruff check src/ --fix

# Type check
uv run mypy src/
```

### Commit Messages

Follow conventional commits:

```
type(scope): description

[optional body]

[optional footer]
```

**Types:**
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation
- `style`: Formatting, no code change
- `refactor`: Code restructure, no behavior change
- `test`: Adding/fixing tests
- `chore`: Maintenance, dependencies

**Examples:**
```
feat(render): add LaTeX document rendering
fix(kanban): correct card ordering after move
docs: update API reference for sync endpoints
test(dither): add edge case tests for Floyd-Steinberg
```

---

## Pull Request Process

### Before Submitting

1. **Tests pass**: `uv run pytest`
2. **Linting passes**: `uv run ruff check src/`
3. **Types check**: `uv run mypy src/`
4. **Docs updated**: If you changed APIs or added features

### PR Template

```markdown
## Summary
Brief description of changes.

## Type of Change
- [ ] Bug fix
- [ ] New feature
- [ ] Documentation
- [ ] Refactor

## Testing
Describe how you tested these changes.

## Checklist
- [ ] Tests pass locally
- [ ] Code follows project style
- [ ] Documentation updated (if applicable)
- [ ] No breaking changes (or documented if necessary)
```

### Review Process

1. Submit PR against `main` branch
2. Automated checks run (CI)
3. Maintainer review
4. Address feedback
5. Merge!

---

## Architecture Guidelines

### Hexagonal Architecture

Keep business logic in the **pure core** (no I/O):

```python
# GOOD: Pure function, testable without mocks
def apply_dithering(image: Image, algorithm: str) -> Image:
    """Pure image transformation."""
    ...

# BAD: Mixing I/O with logic
def render_and_save(path: str) -> None:
    """Reads file, processes, saves - hard to test."""
    ...
```

### Testing Philosophy

- **Unit tests**: Pure logic, no I/O, fast
- **Integration tests**: API endpoints with TestClient
- **No mocks** for the core - design makes mocking unnecessary

```python
# Unit test example
def test_dither_produces_binary_output():
    image = create_test_image()
    result = floyd_steinberg_dither(image)
    assert all(p in (0, 255) for p in result.getdata())

# Integration test example
def test_render_text_endpoint():
    response = client.get("/render/text?text=Hello")
    assert response.status_code == 200
    assert response.headers["content-type"] == "image/bmp"
```

### E-Ink Constraints

When contributing UI or rendering code, remember:

- **No smooth animations**: Discrete state changes only
- **High contrast**: Design for 1-bit first, add grayscale later
- **Information density**: Screen space is precious
- **Offline-first**: Never block on network

---

## Code Style

### Python

- Follow PEP 8 (enforced by Ruff)
- Type hints required for public functions
- Docstrings for public functions and classes

```python
def render_text_page(
    text: str,
    width: int,
    height: int,
    font_size: int = 14,
) -> Image:
    """
    Render text as a PIL Image.

    Args:
        text: The text content to render.
        width: Image width in pixels.
        height: Image height in pixels.
        font_size: Font size in points.

    Returns:
        PIL Image in grayscale mode.
    """
    ...
```

### TypeScript

- Use TypeScript strictly (no `any`)
- Prefer functional components with hooks
- Use Tailwind for styling

---

## Documentation

### When to Update Docs

- Adding a new API endpoint → Update `docs/API.md`
- Changing architecture → Update `docs/ARCHITECTURE.md`
- New feature → Update relevant docs + README if significant

### Documentation Style

- Use clear, concise language
- Include code examples
- Add diagrams for complex concepts (ASCII art preferred)
- Keep the 5-minute reader in mind

---

## Reporting Issues

### Bug Reports

Include:
1. **What happened**: Describe the bug
2. **Expected behavior**: What should have happened
3. **Steps to reproduce**: How to trigger it
4. **Environment**: OS, Python version, etc.
5. **Logs/errors**: If applicable

### Feature Requests

Include:
1. **Problem**: What problem does this solve?
2. **Proposed solution**: How might it work?
3. **Alternatives**: Other approaches considered
4. **Target user**: Who benefits?

### UX Friction

For e-ink device UX issues, use the [friction log](../notes/ux-friction.md) template.

---

## Community

### Communication

- **GitHub Issues**: Bug reports, feature requests
- **GitHub Discussions**: Coming soon
- **Pull Requests**: Code contributions

### Code of Conduct

Be respectful, inclusive, and constructive. We're all here to build something useful.

---

## License

By contributing, you agree that your contributions will be licensed under the MIT License.

---

## Questions?

Open an issue with the `question` label, or reach out via GitHub Discussions.

Thank you for contributing to distraction-free computing!
