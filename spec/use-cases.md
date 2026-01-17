# Artist-OS Use Cases

## Target User Profile

**Primary Users**: Industrial designers, knowledge workers, filmmakers seeking lo-fi, distraction-free computing.

**Key Characteristics**:
- Preference for focused, single-task workflows
- Value reading/processing over multimedia
- Appreciate "no smooth animations" paradigm
- Need offline-first, privacy-respecting tools

---

## Core Use Cases

### UC-001: PDF/EPUB Reading

**Actor**: Knowledge Worker
**Goal**: Read and annotate documents in a distraction-free environment

**Preconditions**:
- Document loaded on device or synced via local network
- Device has sufficient battery

**Main Flow**:
1. User opens document from library
2. System renders page optimized for e-ink (1-bit or 4-bit grayscale)
3. User navigates via physical buttons or gestures
4. User can adjust font size, margins, line spacing
5. System remembers reading position

**Success Criteria**:
- Page renders in < 500ms
- Battery consumption < 1% per hour of reading
- No network required after initial sync

**Phase 1 Implementation** (Server-side):
```
GET /render/document?path={path}&page={n}&format=epub|pdf
Response: 1-bit BMP image sized for device display
```

---

### UC-002: LaTeX/Math Document Viewing

**Actor**: Researcher, Student
**Goal**: View mathematical documents with proper equation rendering

**Preconditions**:
- LaTeX source or compiled PDF available

**Main Flow**:
1. User selects LaTeX document
2. System compiles/renders to high-quality bitmap
3. User can zoom into equations
4. Equations remain crisp at all zoom levels

**Success Criteria**:
- Equations render correctly (no missing symbols)
- Pan/zoom is responsive (< 200ms)

**Phase 1 Implementation**:
```
GET /render/latex?source={path}&page={n}&dpi=200
Response: Dithered grayscale image
```

---

### UC-003: Kanban Task Management

**Actor**: Creative Professional
**Goal**: Manage project tasks in a visual board format

**Preconditions**:
- Task database synced locally

**Main Flow**:
1. User opens kanban view
2. System displays columns: Backlog, In Progress, Review, Done
3. User navigates to card using buttons/gestures
4. User can move cards between columns
5. Changes sync when WiFi available

**Success Criteria**:
- Board renders all visible cards in < 1s
- Card moves persist locally immediately
- Sync conflicts resolve automatically (CRDT)

**Phase 1 Implementation**:
```
GET /render/kanban?board={id}&viewport={x,y,w,h}
POST /api/kanban/move?card={id}&column={target}
```

---

### UC-004: Creative Ideation Capture

**Actor**: Industrial Designer, Filmmaker
**Goal**: Quickly capture ideas without friction

**Preconditions**:
- Device in standby mode

**Main Flow**:
1. User presses quick-capture button
2. System presents minimal input interface
3. User enters text or (future) sketches idea
4. System saves with timestamp and optional tags
5. Ideas sync to local archive

**Success Criteria**:
- Time from button press to input ready: < 2s
- Captured content never lost (write-ahead log)

---

### UC-005: Nature/Outdoor Reading

**Actor**: Any user in outdoor environment
**Goal**: Use device in various lighting and weather conditions

**Preconditions**:
- Device is waterproof (IPX7/IPX8)
- Frontlight available for low-light conditions

**Main Flow**:
1. User takes device outdoors
2. E-ink display remains readable in direct sunlight
3. If lighting dims, user activates frontlight
4. Device survives rain/splashes
5. Extended battery life enables full-day use

**Success Criteria**:
- Display readable in 100,000 lux (direct sun)
- Frontlight provides even illumination
- Battery lasts 1 week+ with typical use
- IPX7 minimum (30 min at 1m depth)

---

## Future Use Cases (Phase 3+)

### UC-F01: Stylus Annotations
- Pressure-sensitive drawing on documents
- Handwriting recognition for search

### UC-F02: Multi-Device Sync
- CRDT-based real-time collaboration
- Peer-to-peer sync without cloud

### UC-F03: External Display
- Connect to larger e-ink display for desk use
- Magnetic dock with data passthrough

---

## Use Case Priority Matrix

| Use Case | Priority | Phase | Complexity |
|----------|----------|-------|------------|
| UC-001 PDF/EPUB | P0 | 1 | Medium |
| UC-002 LaTeX | P1 | 1 | Medium |
| UC-003 Kanban | P1 | 1 | High |
| UC-004 Ideation | P2 | 2 | Low |
| UC-005 Outdoor | P0 | 1 | Hardware |
| UC-F01 Stylus | P3 | 3 | High |
| UC-F02 Multi-Sync | P2 | 2 | High |
| UC-F03 Ext Display | P3 | 3 | Medium |
