# Artist-OS Documentation

Welcome to the Artist-OS documentation. This guide will help you understand, use, and contribute to the project.

## Quick Navigation

| Document | Description | Reading Time |
|----------|-------------|--------------|
| [Quickstart](./QUICKSTART.md) | Get up and running in 5 minutes | 5 min |
| [Vision](./VISION.md) | Why we're building this | 10 min |
| [Architecture](./ARCHITECTURE.md) | Technical deep dive | 20 min |
| [API Reference](./API.md) | Backend API documentation | Reference |
| [Contributing](./CONTRIBUTING.md) | How to contribute | 10 min |

## What is Artist-OS?

Artist-OS is an open-source project building a **distraction-free computing environment** for e-ink devices. Think of it as a hackable, repairable alternative to Kindle/Kobo with a focus on:

- **Lo-fi computing**: E-ink constraints as features, not limitations
- **Local-first**: Your data stays with you, no cloud required
- **Right-to-repair**: Open hardware, open software, replaceable components
- **Spec-driven development**: Define behavior first, implement second

## Project Components

```
┌─────────────────────────────────────────────────────────────────┐
│                        ARTIST-OS                                 │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│   ┌──────────────────┐      ┌──────────────────┐                │
│   │   Web Prototype  │      │   Python Server  │                │
│   │   (Next.js)      │      │   (FastAPI)      │                │
│   │                  │      │                  │                │
│   │ • Landing page   │      │ • E-ink renderer │                │
│   │ • UI mockups     │      │ • Document API   │                │
│   │ • Design system  │      │ • Kanban API     │                │
│   │                  │      │ • Sync protocol  │                │
│   └──────────────────┘      └──────────────────┘                │
│                                                                  │
│   ┌──────────────────┐      ┌──────────────────┐                │
│   │   Specifications │      │   Hardware Docs  │                │
│   │                  │      │                  │                │
│   │ • Use cases      │      │ • Requirements   │                │
│   │ • UI principles  │      │ • Device options │                │
│   │ • Sync protocol  │      │ • Enclosure      │                │
│   └──────────────────┘      └──────────────────┘                │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

## Current Status

| Component | Status | Phase |
|-----------|--------|-------|
| Specifications | Complete | 1 |
| Python server | In progress | 1 |
| Web prototype | Deployed | 1 |
| E-ink rendering | Basic implementation | 1 |
| Kanban board | API complete | 1 |
| Sync protocol | Designed | 2 |
| Custom hardware | Planning | 3 |

## Target Users

- **Industrial designers** seeking focused reading/annotation
- **Knowledge workers** wanting distraction-free document processing
- **Filmmakers** needing script reading without notifications
- **Anyone** who values offline-first, repairable technology

## Specifications (Deep Reading)

For detailed specifications, see the `/spec` directory:

- [Use Cases](../spec/use-cases.md) - User stories and requirements
- [UI Principles](../spec/ui-principles.md) - Design philosophy and patterns
- [Hardware Requirements](../spec/hardware-requirements.md) - Device specifications
- [Sync Protocol](../spec/sync-protocol.md) - Local-first sync design

## Getting Help

- **Issues**: [GitHub Issues](https://github.com/stussysenik/artist-os/issues)
- **Discussions**: Coming soon
- **UX Feedback**: See [notes/ux-friction.md](../notes/ux-friction.md)

---

*"Lo-fi computing for focused minds"*
