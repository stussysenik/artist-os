# UX Friction Log

This document tracks friction points and feature requests discovered during daily use of e-ink devices. These observations inform the Artist-OS custom hardware/software development.

## How to Use This Log

1. **Capture immediately**: When you notice friction, write it down right away
2. **Be specific**: Include context (device, app, situation)
3. **Note frequency**: Is this a daily annoyance or rare edge case?
4. **Suggest solutions**: If you have ideas, include them

---

## Template

```markdown
### [Date] - [Brief Title]

**Device**: [Kobo/Open Book/etc.]
**App/Context**: [KOReader/Stock reader/etc.]
**Frequency**: [Daily/Weekly/Rare]

**What Happened**:
[Describe the friction point]

**Expected Behavior**:
[What should have happened]

**Possible Solution**:
[Your ideas for fixing this]

**Priority**: [P0-Critical/P1-High/P2-Medium/P3-Low]
```

---

## Friction Log

### Example Entry - 2025-01-XX - Page Turn Delay

**Device**: Kobo Libra 2
**App/Context**: KOReader, reading PDF
**Frequency**: Every page turn

**What Happened**:
Page turn takes ~800ms with full refresh. For quick scanning through a document, this adds significant delay.

**Expected Behavior**:
Option for faster partial refresh when accuracy isn't critical.

**Possible Solution**:
- Add "fast mode" toggle that uses partial refresh
- Smart detection: full refresh every N pages
- Let user configure refresh strategy per document type

**Priority**: P2-Medium

---

### Example Entry - 2025-01-XX - No Quick Capture

**Device**: Kobo Libra 2
**App/Context**: General use
**Frequency**: Several times daily

**What Happened**:
Had an idea while reading. No quick way to capture it without leaving the book, opening notes app, etc.

**Expected Behavior**:
Hardware button or gesture for instant note capture.

**Possible Solution**:
- Dedicated capture button on custom hardware
- "Floating" quick-note overlay
- Voice memo option (needs mic hardware)

**Priority**: P1-High

---

## Categories

### Reading Experience
<!-- Friction points related to document reading -->

### Navigation
<!-- Issues with moving around the interface -->

### Sync & Data
<!-- Problems with file transfer, backup, sync -->

### Hardware
<!-- Physical device issues (buttons, screen, battery) -->

### Outdoor Use
<!-- Issues specific to outdoor/nature usage -->

### Night Reading
<!-- Frontlight and low-light issues -->

---

## Wishlist

Features that would be nice to have but aren't critical:

1. [ ] Quick toggle between multiple books
2. [ ] Reading statistics/time tracking
3. [ ] Pomodoro timer integration
4. [ ] Weather/outdoor conditions on status bar
5. [ ] Battery percentage (not just icon)

---

## Resolved

Friction points that have been addressed:

<!-- Move resolved items here with solution notes -->
