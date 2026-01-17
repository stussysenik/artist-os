# API Reference

Complete reference for the Artist-OS backend API.

**Base URL**: `http://localhost:8080`

**Interactive Docs**:
- Swagger UI: http://localhost:8080/docs
- ReDoc: http://localhost:8080/redoc

---

## Table of Contents

- [Overview](#overview)
- [Health & Status](#health--status)
- [Rendering API](#rendering-api)
- [Documents API](#documents-api)
- [Kanban API](#kanban-api)
- [Sync API](#sync-api)

---

## Overview

### Response Format

Successful responses return data directly. Error responses follow this format:

```json
{
  "detail": "Error message here"
}
```

### Authentication

Currently, no authentication is required. This will be added in Phase 2.

### Device Presets

Several endpoints accept a `device` parameter for target-specific rendering:

| Device | Resolution | Description |
|--------|------------|-------------|
| `default` | 800×600 | Generic e-ink display |
| `kobo_libra_2` | 1264×1680 | Kobo Libra 2 |
| `inkplate_6_motion` | 1024×758 | Inkplate 6 MOTION |

---

## Health & Status

### GET /

Root endpoint with API information.

**Response:**
```json
{
  "service": "Artist-OS",
  "version": "0.1.0",
  "status": "running",
  "docs": "/docs"
}
```

### GET /health

Health check for monitoring.

**Response:**
```json
{
  "status": "healthy"
}
```

---

## Rendering API

All rendering endpoints return BMP images optimized for e-ink displays.

### GET /render/text

Render plain text as an image.

**Parameters:**

| Name | Type | Required | Default | Description |
|------|------|----------|---------|-------------|
| `text` | string | Yes | - | Text content to render |
| `device` | string | No | `default` | Target device preset |
| `font_size` | int | No | `14` | Font size (8-48) |
| `title` | string | No | - | Optional title header |

**Example:**
```bash
curl "http://localhost:8080/render/text?text=Hello%20World&font_size=18"
```

**Response:** `image/bmp` (1-bit)

---

### GET /render/document

Render a document page as an image.

**Parameters:**

| Name | Type | Required | Default | Description |
|------|------|----------|---------|-------------|
| `path` | string | Yes | - | Path relative to library |
| `page` | int | No | `1` | Page number (1-indexed) |
| `device` | string | No | `default` | Target device preset |
| `mode` | string | No | `1bit` | Color depth: `1bit`, `4bit`, `8bit` |

**Supported Formats:** PDF, EPUB, MOBI

**Example:**
```bash
curl "http://localhost:8080/render/document?path=books/mybook.pdf&page=5"
```

**Response:** `image/bmp`

**Headers:**
- `X-Page`: Current page number
- `X-Device`: Device used for rendering
- `ETag`: Content hash for caching
- `Cache-Control`: `public, max-age=3600`

---

### GET /render/kanban

Render a kanban board as an image.

**Parameters:**

| Name | Type | Required | Default | Description |
|------|------|----------|---------|-------------|
| `board_id` | string | Yes | - | Board ID |
| `device` | string | No | `default` | Target device preset |
| `mode` | string | No | `1bit` | Color depth: `1bit`, `4bit` |

**Example:**
```bash
curl "http://localhost:8080/render/kanban?board_id=abc123"
```

**Response:** `image/bmp`

---

### GET /render/preview

Generate a thumbnail preview of a document.

**Parameters:**

| Name | Type | Required | Default | Description |
|------|------|----------|---------|-------------|
| `path` | string | Yes | - | Path relative to library |
| `device` | string | No | `default` | Target device (affects size) |

**Example:**
```bash
curl "http://localhost:8080/render/preview?path=books/mybook.pdf"
```

**Response:** `image/png` (1/4 resolution grayscale)

---

## Documents API

### GET /api/documents

List all documents in the library.

**Parameters:**

| Name | Type | Required | Default | Description |
|------|------|----------|---------|-------------|
| `page` | int | No | `1` | Page number |
| `page_size` | int | No | `20` | Items per page |
| `format` | string | No | - | Filter by format (pdf, epub, txt) |

**Response:**
```json
{
  "documents": [
    {
      "id": "abc123def456",
      "filename": "mybook.pdf",
      "path": "books/mybook.pdf",
      "format": "pdf",
      "size_bytes": 1234567,
      "checksum": "a1b2c3d4e5f6",
      "title": "My Book Title",
      "author": "Author Name",
      "created_at": "2025-01-15T10:30:00Z",
      "modified_at": "2025-01-15T10:30:00Z"
    }
  ],
  "total": 42,
  "page": 1,
  "page_size": 20
}
```

---

### POST /api/documents

Upload a new document.

**Request:** `multipart/form-data`

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `file` | file | Yes | Document file |
| `path` | string | No | Target path in library |

**Example:**
```bash
curl -X POST "http://localhost:8080/api/documents" \
  -F "file=@mybook.pdf" \
  -F "path=books/"
```

**Response:**
```json
{
  "id": "abc123def456",
  "filename": "mybook.pdf",
  "path": "books/mybook.pdf",
  "format": "pdf",
  "size_bytes": 1234567,
  "checksum": "a1b2c3d4e5f6",
  "created_at": "2025-01-15T10:30:00Z",
  "modified_at": "2025-01-15T10:30:00Z"
}
```

---

### GET /api/documents/{id}

Get document metadata by ID.

**Response:**
```json
{
  "id": "abc123def456",
  "filename": "mybook.pdf",
  "path": "books/mybook.pdf",
  "format": "pdf",
  "size_bytes": 1234567,
  "checksum": "a1b2c3d4e5f6",
  "title": "My Book Title",
  "author": "Author Name",
  "created_at": "2025-01-15T10:30:00Z",
  "modified_at": "2025-01-15T10:30:00Z"
}
```

---

### DELETE /api/documents/{id}

Delete a document.

**Response:**
```json
{
  "status": "deleted",
  "id": "abc123def456"
}
```

---

## Kanban API

### Data Models

**KanbanBoard:**
```json
{
  "id": "abc12345",
  "name": "My Project",
  "description": "Project description",
  "cards": [],
  "created_at": "2025-01-15T10:30:00Z",
  "modified_at": "2025-01-15T10:30:00Z"
}
```

**KanbanCard:**
```json
{
  "id": "card1234",
  "title": "Task title",
  "description": "Task description",
  "column": "backlog",
  "tags": ["urgent", "bug"],
  "sort_order": 1.0,
  "created_at": "2025-01-15T10:30:00Z",
  "modified_at": "2025-01-15T10:30:00Z",
  "due_date": null
}
```

**Column Types:** `backlog`, `active`, `review`, `done`

---

### GET /api/kanban/boards

List all kanban boards.

**Response:**
```json
[
  {
    "id": "abc12345",
    "name": "My Project",
    "card_count": 12,
    "modified_at": "2025-01-15T10:30:00Z"
  }
]
```

---

### POST /api/kanban/boards

Create a new board.

**Parameters:**

| Name | Type | Required | Description |
|------|------|----------|-------------|
| `name` | string | Yes | Board name |
| `description` | string | No | Board description |

**Example:**
```bash
curl -X POST "http://localhost:8080/api/kanban/boards?name=My%20Project"
```

**Response:** Full `KanbanBoard` object

---

### GET /api/kanban/boards/{board_id}

Get a board with all its cards.

**Response:** Full `KanbanBoard` object with `cards` array

---

### DELETE /api/kanban/boards/{board_id}

Delete a board.

**Response:**
```json
{
  "status": "deleted",
  "board_id": "abc12345"
}
```

---

### GET /api/kanban/boards/{board_id}/columns

Get cards organized by column.

**Response:**
```json
{
  "backlog": [
    { "id": "card1", "title": "Task 1", ... }
  ],
  "active": [
    { "id": "card2", "title": "Task 2", ... }
  ],
  "review": [],
  "done": [
    { "id": "card3", "title": "Task 3", ... }
  ]
}
```

---

### POST /api/kanban/boards/{board_id}/cards

Create a new card.

**Request Body:**
```json
{
  "title": "New task",
  "description": "Task description",
  "column": "backlog",
  "tags": ["feature"]
}
```

**Response:** Full `KanbanCard` object

---

### GET /api/kanban/boards/{board_id}/cards/{card_id}

Get a specific card.

**Response:** Full `KanbanCard` object

---

### PATCH /api/kanban/boards/{board_id}/cards/{card_id}

Update a card.

**Parameters:**

| Name | Type | Required | Description |
|------|------|----------|-------------|
| `title` | string | No | New title |
| `description` | string | No | New description |
| `tags` | array | No | New tags list |
| `due_date` | datetime | No | Due date |

**Response:** Updated `KanbanCard` object

---

### POST /api/kanban/boards/{board_id}/cards/{card_id}/move

Move a card to a different column or position.

**Request Body:**
```json
{
  "column": "active",
  "position": 0
}
```

- `position`: Index within the column (null = append to end)

**Response:** Updated `KanbanCard` object

---

### DELETE /api/kanban/boards/{board_id}/cards/{card_id}

Delete a card.

**Response:**
```json
{
  "status": "deleted",
  "card_id": "card1234"
}
```

---

## Sync API

Implements device synchronization using vector clocks.

### GET /sync/status

Get current sync status.

**Response:**
```json
{
  "server_version": "1.0.0",
  "server_id": "server-abc123",
  "vector_clock": {
    "server-abc123": 1000,
    "device-a": 42
  },
  "last_sync": "2025-01-15T10:30:00Z",
  "pending_changes": 0
}
```

---

### POST /sync/pull

Pull changes since a vector clock.

**Request Body:**
```json
{
  "device_id": "device-a",
  "since": {
    "server-abc123": 950,
    "device-a": 42
  }
}
```

**Response:**
```json
{
  "changes": [
    {
      "change_type": "document",
      "operation": "upsert",
      "data": { ... },
      "vector_clock": { "server-abc123": 1000 },
      "timestamp": "2025-01-15T10:30:00Z"
    }
  ],
  "current_clock": {
    "server-abc123": 1000,
    "device-a": 42
  }
}
```

---

### POST /sync/push

Push local changes to server.

**Request Body:**
```json
{
  "device_id": "device-a",
  "changes": [
    {
      "change_type": "progress",
      "operation": "upsert",
      "data": {
        "document_id": "doc-123",
        "position_type": "page",
        "position_value": 42
      },
      "vector_clock": { "device-a": 43 },
      "timestamp": "2025-01-15T10:35:00Z"
    }
  ]
}
```

**Response:**
```json
{
  "accepted": 1,
  "conflicts": [],
  "new_clock": {
    "server-abc123": 1001,
    "device-a": 43
  }
}
```

---

## Error Codes

| HTTP Status | Description |
|-------------|-------------|
| 200 | Success |
| 400 | Bad request (invalid parameters) |
| 404 | Resource not found |
| 500 | Internal server error |

---

## Rate Limiting

No rate limiting in development. Production deployment should add appropriate limits.

---

## Changelog

| Version | Changes |
|---------|---------|
| 0.1.0 | Initial API release |

---

*For the full sync protocol specification, see [spec/sync-protocol.md](../spec/sync-protocol.md)*
