# Artist-OS Sync Protocol Specification

## Design Philosophy

> "Local-first: the device works offline. Sync is a bonus, not a requirement."

Artist-OS sync is designed around these principles:
1. **Offline-first**: All operations succeed locally immediately
2. **Private**: No mandatory cloud services
3. **Conflict-free**: CRDT-based merge without user intervention
4. **Peer-to-peer capable**: Sync between devices directly when possible

---

## Architecture Overview

```
┌─────────────────────────────────────────────────────────────────────┐
│                        SYNC ARCHITECTURE                            │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│   ┌───────────────┐         ┌───────────────┐                      │
│   │   Device A    │◀───────▶│   Device B    │   Peer-to-Peer       │
│   │  (E-Ink)      │  WiFi   │  (E-Ink)      │   (Optional)         │
│   └───────┬───────┘         └───────────────┘                      │
│           │                                                         │
│           │ WiFi                                                    │
│           ▼                                                         │
│   ┌───────────────┐                                                │
│   │   Home Hub    │   Raspberry Pi / NAS / Laptop                  │
│   │  (Optional)   │   Running sync server                          │
│   │               │                                                 │
│   │  ┌─────────┐  │                                                │
│   │  │ SQLite  │  │   Local database                               │
│   │  └─────────┘  │                                                │
│   │  ┌─────────┐  │                                                │
│   │  │  CRDT   │  │   Conflict resolution                          │
│   │  │ Engine  │  │                                                │
│   │  └─────────┘  │                                                │
│   └───────────────┘                                                │
│                                                                     │
│   NO CLOUD REQUIRED (but can add optional encrypted backup)        │
│                                                                     │
└─────────────────────────────────────────────────────────────────────┘
```

---

## Data Types

### Document

Represents a file (EPUB, PDF, etc.) synced to the device.

```typescript
interface Document {
  id: UUID;                    // Stable identifier
  path: string;                // Relative path in library
  filename: string;            // Display name
  format: "epub" | "pdf" | "txt" | "md";
  size_bytes: number;
  checksum_sha256: string;     // Content integrity

  // Metadata
  title?: string;
  author?: string;
  created_at: ISO8601;
  modified_at: ISO8601;

  // Sync state
  sync_version: VectorClock;
  local_changes: boolean;
}
```

### ReadingProgress

Tracks position within a document.

```typescript
interface ReadingProgress {
  document_id: UUID;

  // Position (format-dependent)
  position: {
    type: "page" | "cfi" | "percent";
    value: string | number;
  };

  // Statistics
  time_spent_seconds: number;
  started_at: ISO8601;
  last_read_at: ISO8601;
  finished: boolean;

  // CRDT: Last-write-wins with timestamp
  sync_version: LWWRegister<ISO8601>;
}
```

### Annotation

User annotations on documents.

```typescript
interface Annotation {
  id: UUID;
  document_id: UUID;

  // Location
  location: {
    type: "page" | "cfi" | "range";
    start: string;
    end?: string;
  };

  // Content
  type: "highlight" | "note" | "bookmark";
  text?: string;               // User's note
  highlighted_text?: string;   // Captured text
  color?: "yellow" | "blue" | "green" | "red";

  created_at: ISO8601;
  modified_at: ISO8601;
  deleted: boolean;            // Soft delete for sync

  // CRDT: Add-only set with tombstones
  sync_version: VectorClock;
}
```

### KanbanCard

Task card for kanban boards.

```typescript
interface KanbanCard {
  id: UUID;
  board_id: UUID;

  // Content
  title: string;
  description?: string;
  tags: string[];

  // Position
  column: "backlog" | "active" | "review" | "done";
  sort_order: FractionalIndex;  // Supports reordering without renumbering

  // Metadata
  created_at: ISO8601;
  modified_at: ISO8601;
  due_date?: ISO8601;

  // CRDT: Each field is LWW, column changes use vector clock
  sync_version: VectorClock;
}
```

---

## CRDT Strategy

### Overview

We use a combination of CRDT types:

| Data Type | CRDT Strategy | Rationale |
|-----------|---------------|-----------|
| Document metadata | LWW-Register | Simple, last edit wins |
| Reading progress | LWW-Register | Only one "current" position |
| Annotations | OR-Set | Can add/remove independently |
| Kanban cards | LWW per field | Granular conflict resolution |
| Card ordering | Fractional indexing | Preserves relative order |

### Vector Clocks

Each device maintains a vector clock for tracking causality.

```typescript
type VectorClock = Map<DeviceId, LogicalTime>;

// Example:
{
  "device-a": 42,
  "device-b": 17,
  "device-c": 3
}
```

### Conflict Resolution Rules

1. **Last-Write-Wins (LWW)**: For single-value fields, most recent timestamp wins
2. **Add-Wins**: For sets (annotations), adds always succeed, deletes require tombstones
3. **Fractional Indexing**: For ordered lists, use strings like "a", "az", "b" to insert between

---

## Sync Protocol

### Transport

- **Primary**: HTTP REST over local WiFi
- **Secondary**: mDNS/Bonjour for device discovery
- **Future**: libp2p for internet peer-to-peer

### Discovery

Devices discover sync hubs using mDNS:

```
Service: _artist-os-sync._tcp.local
TXT Records:
  version=1
  device_id=<uuid>
  device_name=<friendly name>
```

### Authentication

Local sync uses pre-shared key authentication:

1. User pairs device by entering code displayed on hub
2. Device and hub exchange Ed25519 public keys
3. All subsequent communication signed with device key

### API Endpoints

#### GET /sync/status

Returns current sync state.

```json
{
  "server_version": "1.0.0",
  "device_id": "hub-001",
  "vector_clock": {
    "hub-001": 1000,
    "device-a": 42
  },
  "last_sync": "2025-01-15T10:30:00Z"
}
```

#### POST /sync/pull

Request changes since a vector clock.

Request:
```json
{
  "device_id": "device-a",
  "since": {
    "hub-001": 950,
    "device-a": 42
  }
}
```

Response:
```json
{
  "changes": [
    {
      "type": "document",
      "operation": "upsert",
      "data": { ... },
      "vector_clock": { "hub-001": 1000 }
    }
  ],
  "current_clock": {
    "hub-001": 1000,
    "device-a": 42
  }
}
```

#### POST /sync/push

Push local changes to hub.

Request:
```json
{
  "device_id": "device-a",
  "changes": [
    {
      "type": "reading_progress",
      "operation": "upsert",
      "data": {
        "document_id": "doc-123",
        "position": { "type": "page", "value": 42 }
      },
      "vector_clock": { "device-a": 43 }
    }
  ]
}
```

Response:
```json
{
  "accepted": 1,
  "conflicts": [],
  "new_clock": {
    "hub-001": 1001,
    "device-a": 43
  }
}
```

#### POST /sync/files/upload

Upload document binary content.

```
POST /sync/files/upload
Content-Type: multipart/form-data

file: <binary>
metadata: {
  "id": "doc-123",
  "checksum": "sha256:..."
}
```

#### GET /sync/files/download/{id}

Download document content.

```
GET /sync/files/download/doc-123
Accept: application/octet-stream

Response: <binary document>
```

---

## File Sync Strategy

### Content-Addressable Storage

Files are stored by content hash to enable deduplication:

```
/library/
  /content/
    /ab/cd/abcd1234...sha256  <- actual file content
  /metadata/
    /documents.db             <- SQLite with metadata
```

### Delta Sync (Future)

For large documents, consider:
- rsync-style block-level delta
- Only transfer changed blocks
- Significant complexity; defer to v2

---

## Offline Behavior

### Write Queue

When offline, writes go to a local queue:

```typescript
interface PendingWrite {
  id: UUID;
  created_at: ISO8601;
  type: "document" | "progress" | "annotation" | "kanban";
  operation: "upsert" | "delete";
  data: any;
  retry_count: number;
}
```

### Sync on Reconnect

When WiFi becomes available:

1. Pull remote changes first
2. Merge with local state
3. Push local queue
4. Confirm and clear queue

### Conflict UI

Most conflicts resolve automatically via CRDT. For edge cases:

```
┌─────────────────────────────────────┐
│ Sync Conflict Detected              │
├─────────────────────────────────────┤
│                                     │
│ Reading position for "Book Title"   │
│ conflicts between devices.          │
│                                     │
│ [A] This device: Page 42            │
│ [B] Other device: Page 87           │
│                                     │
│ [Keep A]  [Keep B]  [Keep Latest]  │
│                                     │
└─────────────────────────────────────┘
```

---

## Implementation Notes

### Recommended Libraries

| Component | Library | Language |
|-----------|---------|----------|
| CRDT Engine | Automerge | Rust/JS |
| Database | SQLite | All |
| HTTP Server | FastAPI | Python (Phase 1) |
| mDNS | pyzeroconf | Python |
| P2P (future) | libp2p | Rust |

### Phase 1 Implementation

For the Python server prototype:

```python
# Simplified sync using SQLite + vector clocks
# Full CRDT implementation deferred to Phase 2

@app.post("/sync/push")
async def push_changes(request: SyncPushRequest):
    for change in request.changes:
        # Simple LWW merge
        existing = db.get(change.type, change.data.id)
        if should_accept(existing, change):
            db.upsert(change.type, change.data)
    return SyncPushResponse(...)
```

---

## Security Considerations

### Encryption

- All sync traffic over HTTPS (local cert or mTLS)
- Files encrypted at rest with device key
- Optional: End-to-end encryption for cloud backup

### Privacy

- No telemetry or analytics
- No cloud account required
- Device ID is random UUID (no hardware fingerprint)
- User controls all data locations

### Threat Model

| Threat | Mitigation |
|--------|------------|
| Local network attacker | TLS + device pairing |
| Physical device theft | Optional full-disk encryption |
| Hub compromise | Regular key rotation, audit logs |
| Sync interception | All traffic encrypted |

---

## Future Considerations

### Multi-User (v2)

- Separate content libraries per user
- Shared boards with permissions
- Family library sharing

### Cloud Backup (v2)

- Optional encrypted backup to user's cloud storage
- Support: S3, Backblaze B2, local NAS
- Zero-knowledge encryption (user holds key)

### Real-Time Collaboration (v3)

- Live CRDT sync for shared documents
- Presence indicators
- Commenting/annotation sharing
