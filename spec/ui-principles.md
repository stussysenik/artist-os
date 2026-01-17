# Artist-OS UI Principles

## Core Philosophy

> "Lo-fi computing for focused minds"

Artist-OS embraces the constraints of e-ink technology as features, not limitations. We design for clarity, not spectacle.

---

## Foundational Principles

### 1. No Smooth Animations

**Principle**: Motion is information, not decoration.

**Rationale**: E-ink cannot produce smooth animations without ghosting artifacts. Rather than fight this, we embrace discrete state transitions.

**Implementation**:
- State changes are instantaneous (page flip, not scroll)
- Transitions use dithered fade or instant swap
- Progress indicators use discrete steps, not smooth bars
- Loading states show text updates, not spinners

**Anti-patterns to avoid**:
- Scrolling (use pagination instead)
- Animated transitions between screens
- Progress bars that animate smoothly
- Hover states (no cursor on e-ink)

---

### 2. Explicit Over Implicit

**Principle**: Every system behavior should be discoverable and predictable.

**Implementation**:
- No hidden gestures; all actions have visible affordances
- Settings are findable, not buried
- Side effects are communicated before they happen
- "Undo" is always available for destructive actions

**Examples**:
```
GOOD: [← Back] [Sync Now ↻] [Settings ⚙]
BAD:  Swipe from left edge to go back (undiscoverable)
```

---

### 3. Information Density Over White Space

**Principle**: Screen real estate is precious on small e-ink displays.

**Implementation**:
- Dense but organized layouts
- Multiple information types on one screen
- Collapsible sections, not separate pages
- Monospace fonts for alignment

**Typography stack**:
```
Primary: Inter (reading)
Mono: JetBrains Mono (code, data)
Fallback: System default
```

---

### 4. High Contrast Binary

**Principle**: 1-bit rendering is the native mode of e-ink.

**Implementation**:
- Design in pure black and white first
- Add grayscale only where essential (images)
- Use dithering patterns for shading
- Test all UI in 1-bit mode

**Contrast requirements**:
- Text: Pure black (#000) on pure white (#FFF)
- Interactive elements: 2px minimum border
- Focus indicators: Inverted colors (white on black)

---

### 5. Gestural Minimalism

**Principle**: Physical buttons are more reliable than touch gestures.

**Rationale**: Outdoor use, wet hands, gloves all impair touch accuracy. Buttons work always.

**Button mapping** (reference design):
```
┌─────────────────────────────┐
│                             │
│         [DISPLAY]           │
│                             │
├─────────────────────────────┤
│  [◀]  [▲]  [▼]  [▶]  [●]   │
│  back  up  down next select │
└─────────────────────────────┘
```

**Touch gestures** (when available):
- Tap: Select/activate
- Swipe L/R: Page navigation
- Long press: Context menu
- Pinch: Zoom (if hardware supports)

---

### 6. Offline-First Feedback

**Principle**: The device works without network. Always.

**Implementation**:
- Never block on network operations
- Show local state immediately
- Sync status is informational, not blocking
- Queue actions for later sync

**Sync status patterns**:
```
[✓ Synced 2h ago]     - All good
[↻ Syncing...]        - In progress
[! Pending: 3 items]  - Offline queue
[✗ Sync failed]       - Error (tap for details)
```

---

## Layout Patterns

### Document Reading Layout
```
┌─────────────────────────────────────┐
│ Document Title           [pg 12/48] │
├─────────────────────────────────────┤
│                                     │
│  Lorem ipsum dolor sit amet,        │
│  consectetur adipiscing elit.       │
│  Sed do eiusmod tempor incididunt   │
│  ut labore et dolore magna aliqua.  │
│                                     │
│  Ut enim ad minim veniam, quis      │
│  nostrud exercitation ullamco       │
│  laboris nisi ut aliquip ex ea      │
│  commodo consequat.                 │
│                                     │
├─────────────────────────────────────┤
│ [◀ Prev]            [Next ▶]        │
└─────────────────────────────────────┘
```

### Kanban Board Layout
```
┌─────────────────────────────────────┐
│ Project: Artist-OS     [+ New Card] │
├──────────┬──────────┬───────────────┤
│ BACKLOG  │ ACTIVE   │ DONE          │
├──────────┼──────────┼───────────────┤
│ ┌──────┐ │ ┌──────┐ │ ┌──────┐      │
│ │Task 1│ │ │Task 3│ │ │Task 5│      │
│ └──────┘ │ │ ●●○○ │ │ └──────┘      │
│ ┌──────┐ │ └──────┘ │ ┌──────┐      │
│ │Task 2│ │ ┌──────┐ │ │Task 6│      │
│ └──────┘ │ │Task 4│ │ └──────┘      │
│          │ └──────┘ │               │
├──────────┴──────────┴───────────────┤
│ [◀ Scroll] Card 3 selected [▶ Move] │
└─────────────────────────────────────┘
```

### Settings Layout
```
┌─────────────────────────────────────┐
│ Settings                    [Close] │
├─────────────────────────────────────┤
│ ▼ Display                           │
│   Font Size        [−] 12pt [+]     │
│   Line Spacing     [−] 1.4  [+]     │
│   Margins          [−] 16px [+]     │
│                                     │
│ ▶ Sync (tap to expand)              │
│ ▶ Storage                           │
│ ▶ About                             │
├─────────────────────────────────────┤
│ [Reset Defaults]   [Save & Close]   │
└─────────────────────────────────────┘
```

---

## Visual Language

### Iconography

Use simple, recognizable glyphs:
```
Navigation:  ◀ ▶ ▲ ▼ ● ○
Actions:     ✓ ✗ ↻ ⚙ + −
Status:      ! ⚡ ☀ ☁
Documents:   📄 📁 📚
```

### Dithering Patterns

For grayscale simulation on 1-bit displays:
```
Light (25%):  ░░░░    Medium (50%):  ▒▒▒▒    Dark (75%):  ▓▓▓▓
              ░░░░                   ▒▒▒▒                 ▓▓▓▓
```

### Focus States

```
Unfocused:    ┌──────┐
              │ Item │
              └──────┘

Focused:      ████████
              █ Item █
              ████████

Selected:     ┏━━━━━━┓
              ┃ Item ┃
              ┗━━━━━━┛
```

---

## Accessibility

### Minimum Requirements

- All text minimum 11pt at 200 PPI
- Touch targets minimum 8mm × 8mm
- Color is never the only indicator
- All features accessible via buttons (not just touch)
- Screen reader compatibility for text content

### Frontlight Considerations

- Warm/cool adjustment for time of day
- Minimum brightness suitable for dark-adapted eyes
- Maximum brightness suitable for dim indoor
- Never strobe or flicker
