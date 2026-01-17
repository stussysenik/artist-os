"""
Integration tests for the Artist-OS API.

These tests verify the HTTP endpoints work correctly together.
Uses httpx for async testing with the FastAPI test client.
"""

import pytest
from httpx import ASGITransport, AsyncClient

from artist_os.main import app


@pytest.fixture
async def client():
    """Create an async test client."""
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        yield ac


class TestHealthEndpoints:
    """Tests for health check endpoints."""

    @pytest.mark.asyncio
    async def test_root_returns_service_info(self, client):
        """Root endpoint should return service information."""
        response = await client.get("/")

        assert response.status_code == 200
        data = response.json()
        assert data["service"] == "Artist-OS"
        assert "version" in data
        assert data["status"] == "running"

    @pytest.mark.asyncio
    async def test_health_endpoint(self, client):
        """Health endpoint should return healthy status."""
        response = await client.get("/health")

        assert response.status_code == 200
        assert response.json()["status"] == "healthy"


class TestRenderEndpoints:
    """Tests for rendering endpoints."""

    @pytest.mark.asyncio
    async def test_render_text(self, client):
        """Text rendering endpoint should return an image."""
        response = await client.get(
            "/render/text",
            params={
                "text": "Hello World",
                "device": "default",
            },
        )

        assert response.status_code == 200
        assert response.headers["content-type"] == "image/bmp"
        # BMP files start with "BM"
        assert response.content[:2] == b"BM"

    @pytest.mark.asyncio
    async def test_render_text_with_title(self, client):
        """Text rendering with title should work."""
        response = await client.get(
            "/render/text",
            params={
                "text": "Body text here",
                "title": "My Document",
                "device": "default",
            },
        )

        assert response.status_code == 200
        assert response.headers["content-type"] == "image/bmp"

    @pytest.mark.asyncio
    async def test_render_document_not_found(self, client):
        """Rendering non-existent document should return 404."""
        response = await client.get(
            "/render/document",
            params={
                "path": "nonexistent.pdf",
                "page": 1,
            },
        )

        assert response.status_code == 404


class TestKanbanEndpoints:
    """Tests for kanban API endpoints."""

    @pytest.mark.asyncio
    async def test_list_boards_empty(self, client):
        """Listing boards when none exist should return empty list."""
        response = await client.get("/api/kanban/boards")

        assert response.status_code == 200
        # May return existing boards or empty list
        assert isinstance(response.json(), list)

    @pytest.mark.asyncio
    async def test_create_and_get_board(self, client):
        """Creating a board should make it retrievable."""
        # Create board
        create_response = await client.post(
            "/api/kanban/boards",
            params={
                "name": "Test Board",
                "description": "A test kanban board",
            },
        )

        assert create_response.status_code == 200
        board = create_response.json()
        assert board["name"] == "Test Board"
        board_id = board["id"]

        # Get board
        get_response = await client.get(f"/api/kanban/boards/{board_id}")
        assert get_response.status_code == 200
        assert get_response.json()["name"] == "Test Board"

        # Cleanup
        await client.delete(f"/api/kanban/boards/{board_id}")

    @pytest.mark.asyncio
    async def test_create_card(self, client):
        """Creating a card on a board should work."""
        # Create board first
        board_response = await client.post(
            "/api/kanban/boards",
            params={"name": "Card Test Board"},
        )
        board_id = board_response.json()["id"]

        # Create card
        card_response = await client.post(
            f"/api/kanban/boards/{board_id}/cards",
            json={
                "title": "Test Task",
                "description": "A test task",
                "column": "backlog",
                "tags": ["test"],
            },
        )

        assert card_response.status_code == 200
        card = card_response.json()
        assert card["title"] == "Test Task"
        assert card["column"] == "backlog"

        # Cleanup
        await client.delete(f"/api/kanban/boards/{board_id}")

    @pytest.mark.asyncio
    async def test_move_card(self, client):
        """Moving a card between columns should work."""
        # Create board
        board_response = await client.post(
            "/api/kanban/boards",
            params={"name": "Move Test Board"},
        )
        board_id = board_response.json()["id"]

        # Create card
        card_response = await client.post(
            f"/api/kanban/boards/{board_id}/cards",
            json={"title": "Movable Task", "column": "backlog"},
        )
        card_id = card_response.json()["id"]

        # Move card
        move_response = await client.post(
            f"/api/kanban/boards/{board_id}/cards/{card_id}/move",
            json={"column": "active"},
        )

        assert move_response.status_code == 200
        assert move_response.json()["column"] == "active"

        # Cleanup
        await client.delete(f"/api/kanban/boards/{board_id}")


class TestSyncEndpoints:
    """Tests for sync API endpoints."""

    @pytest.mark.asyncio
    async def test_sync_status(self, client):
        """Sync status endpoint should return server state."""
        response = await client.get("/sync/status")

        assert response.status_code == 200
        data = response.json()
        assert "server_version" in data
        assert "server_id" in data
        assert "vector_clock" in data

    @pytest.mark.asyncio
    async def test_register_device(self, client):
        """Registering a device should succeed."""
        response = await client.post(
            "/sync/register",
            params={
                "device_id": "test-device-001",
                "device_name": "Test E-Ink Device",
            },
        )

        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "registered"
        assert data["device_id"] == "test-device-001"

    @pytest.mark.asyncio
    async def test_pull_changes(self, client):
        """Pulling changes should return change list."""
        response = await client.post(
            "/sync/pull",
            json={
                "device_id": "test-device-001",
                "since": {},
            },
        )

        assert response.status_code == 200
        data = response.json()
        assert "changes" in data
        assert "current_clock" in data

    @pytest.mark.asyncio
    async def test_push_changes(self, client):
        """Pushing changes should be accepted."""
        response = await client.post(
            "/sync/push",
            json={
                "device_id": "test-device-001",
                "changes": [
                    {
                        "change_type": "progress",
                        "operation": "upsert",
                        "data": {"document_id": "doc-123", "page": 42},
                        "vector_clock": {"test-device-001": 1},
                    }
                ],
            },
        )

        assert response.status_code == 200
        data = response.json()
        assert data["accepted"] == 1
        assert "new_clock" in data


class TestDocumentEndpoints:
    """Tests for document management endpoints."""

    @pytest.mark.asyncio
    async def test_list_documents(self, client):
        """Listing documents should return paginated results."""
        response = await client.get("/api/documents/")

        assert response.status_code == 200
        data = response.json()
        assert "documents" in data
        assert "total" in data
        assert "page" in data
        assert "page_size" in data

    @pytest.mark.asyncio
    async def test_list_documents_with_filter(self, client):
        """Filtering documents by format should work."""
        response = await client.get(
            "/api/documents/",
            params={"format_filter": "pdf"},
        )

        assert response.status_code == 200

    @pytest.mark.asyncio
    async def test_get_nonexistent_document(self, client):
        """Getting a nonexistent document should return 404."""
        response = await client.get("/api/documents/nonexistent123")

        assert response.status_code == 404
