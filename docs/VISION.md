# Vision: Why Artist-OS Exists

## The Problem

Modern computing is designed around distraction. Notifications, infinite scroll, smooth animations, and always-on connectivity fight for our attention. For creative professionals who need deep focus - industrial designers reviewing specifications, filmmakers reading scripts, knowledge workers processing research - this environment is hostile.

Existing e-ink devices offer partial relief but come with their own problems:

- **Locked ecosystems**: Kindle ties you to Amazon, Kobo to Kobo's store
- **Cloud dependency**: Your reading data lives on someone else's servers
- **Unrepairable hardware**: Glued batteries, proprietary parts, no schematics
- **Software limitations**: Can't customize, can't extend, can't own

## Our Answer

Artist-OS is an attempt to build something different:

```
┌─────────────────────────────────────────────────────────────────┐
│                                                                  │
│     "Lo-fi computing for focused minds"                         │
│                                                                  │
│     An open, hackable, repairable e-ink computing platform      │
│     that works offline, respects privacy, and treats e-ink      │
│     constraints as features rather than limitations.            │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

## Core Principles

### 1. No Smooth Animations

E-ink displays cannot produce smooth motion without ghosting. Rather than fight this, we embrace it:

- **Instant state transitions** instead of animated transitions
- **Pagination** instead of scrolling
- **Discrete progress indicators** instead of smooth progress bars
- **Text status updates** instead of spinners

This isn't a limitation - it's a feature. When the UI can't distract you with motion, you focus on content.

### 2. Local-First

Your data lives on your device. Period.

- **No cloud account required** to use the device
- **No telemetry** or analytics
- **Sync is optional** and happens over local network
- **You control the data** - export, backup, move freely

If you want cloud backup, you configure it with your own storage (S3, Backblaze, NAS). We never see your data.

### 3. Right-to-Repair

The device should be yours to modify and maintain:

- **Replaceable batteries** without special tools
- **Published schematics** and CAD files
- **Spare parts available** for purchase
- **Standard fasteners** (no proprietary screws)
- **Open firmware** with source code

Target: iFixit repairability score of 8/10 or higher.

### 4. Spec-Driven Development

We define behavior before writing code:

1. **Write the spec** - What should happen?
2. **Write the test** - How do we verify it?
3. **Write the code** - Make the test pass

This produces software that does exactly what we intend, nothing more.

## Who Is This For?

### Primary Users

**Industrial Designers**: Review specifications, annotate drawings, research materials - without notifications interrupting flow state.

**Knowledge Workers**: Process research papers, take notes, organize thoughts in a kanban-style system - all offline.

**Filmmakers**: Read and annotate scripts in various lighting conditions, including direct sunlight on outdoor shoots.

**Anyone seeking focus**: If you've ever wished your reading device was more hackable, more private, or more repairable - this is for you.

### Not For

- People who need multimedia playback
- People who prefer cloud-first, seamless sync
- People who want a polished, consumer-grade product (not yet)

## The Hardware Vision

### Phase 1: Daily Driver (Now)

Use existing devices (Kobo Libra 2 with KOReader) for daily validation while building the software stack.

### Phase 2: Development Platform (Next)

Build on the Open Book Touch - an open-source e-ink device - to develop the embedded firmware.

### Phase 3: Custom Hardware (Future)

Design a custom device around the Inkplate 6 MOTION with:

- Custom waterproof enclosure (IPX7+)
- Integrated frontlight (warm/cool)
- Replaceable battery
- Physical page turn buttons
- Optional stylus support

```
┌─────────────────────────────────────────────────────────────────┐
│                                                                  │
│     ┌─────────────────────────────────────────────┐             │
│     │                                             │             │
│     │                                             │             │
│     │              E-INK DISPLAY                  │             │
│     │              6" / 300 PPI                   │             │
│     │                                             │             │
│     │                                             │             │
│     └─────────────────────────────────────────────┘             │
│                                                                  │
│     [◀ back] [▲ up] [▼ down] [▶ next] [● select]               │
│                                                                  │
│     Features:                                                    │
│     • IPX7 waterproof                                           │
│     • 1 week battery life                                       │
│     • User-replaceable battery                                  │
│     • USB-C charging                                            │
│     • WiFi + Bluetooth                                          │
│     • MicroSD expansion                                         │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

## Technical Philosophy

### Hexagonal Architecture

The software follows ports and adapters architecture:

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

The **pure core** contains all business logic with no I/O dependencies. This makes it:
- Fully testable without mocks
- Portable across platforms
- Easy to reason about

**Adapters** handle the messy real-world interfaces (displays, filesystems, networks).

### CRDT-Based Sync

When devices do sync, they use CRDTs (Conflict-free Replicated Data Types) to merge changes without conflicts:

- **No "sync conflicts"** that require user intervention
- **Works offline** - queue changes, sync when connected
- **Peer-to-peer capable** - sync directly between devices

## Inspiration

This project draws from several sources:

- **[Playbit](https://playb.it)**: rsms's vision of minimal, focused computing
- **[Local-First Software](https://www.localfirst.fm/6)**: The local-first movement's principles
- **[KOReader](https://github.com/koreader/koreader)**: Proving e-ink devices can be open
- **[iFixit](https://www.ifixit.com)**: Right-to-repair as a design requirement
- **[Hexagonal Architecture](https://en.wikipedia.org/wiki/Hexagonal_architecture_(software))**: Clean, testable software design

## Roadmap

### Phase 1: Foundation (Current)

- [x] Define specifications (use cases, UI principles, hardware requirements)
- [x] Build Python server prototype
- [x] Implement basic rendering pipeline (text, dithering)
- [x] Create web prototype for design exploration
- [ ] Complete document rendering (PDF, EPUB)
- [ ] Implement full sync protocol

### Phase 2: Integration

- [ ] Port server to embedded-friendly Rust
- [ ] Build on Open Book Touch hardware
- [ ] Implement offline-first data layer
- [ ] Create device-side UI

### Phase 3: Hardware

- [ ] Design custom enclosure
- [ ] Integrate frontlight system
- [ ] Achieve waterproof rating
- [ ] Small batch production run

## Join Us

Artist-OS is open source and welcomes contributors:

- **Code**: Python (backend), TypeScript (frontend), Rust (future embedded)
- **Design**: UI/UX for e-ink constraints
- **Hardware**: CAD, electronics, enclosure design
- **Documentation**: Technical writing, tutorials
- **Testing**: Use the software, report friction points

See [CONTRIBUTING.md](./CONTRIBUTING.md) to get started.

---

*"The best interface is the one that disappears."*
