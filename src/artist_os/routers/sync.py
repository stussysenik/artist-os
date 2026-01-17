"""
Sync Router

API endpoints for device synchronization.
Implements a simplified version of the sync protocol spec.

Phase 1: Simple pull/push without full CRDT (to be enhanced in Phase 2)
"""

import hashlib
import json
import logging
from datetime import datetime
from pathlib import Path
from typing import Any

from fastapi import APIRouter, HTTPException, Query
from pydantic import BaseModel, Field

from artist_os.config import settings

logger = logging.getLogger(__name__)

router = APIRouter()


class VectorClock(BaseModel):
    """Vector clock for causality tracking."""

    clocks: dict[str, int] = Field(default_factory=dict)

    def increment(self, device_id: str) -> None:
        """Increment clock for a device."""
        self.clocks[device_id] = self.clocks.get(device_id, 0) + 1

    def merge(self, other: "VectorClock") -> None:
        """Merge with another vector clock (take max)."""
        for device_id, time in other.clocks.items():
            self.clocks[device_id] = max(self.clocks.get(device_id, 0), time)

    def is_after(self, other: "VectorClock") -> bool:
        """Check if this clock is causally after another."""
        for device_id, time in other.clocks.items():
            if self.clocks.get(device_id, 0) < time:
                return False
        return True


class SyncStatus(BaseModel):
    """Current sync status."""

    server_version: str = "1.0.0"
    server_id: str
    vector_clock: dict[str, int]
    last_sync: datetime | None
    pending_changes: int


class SyncChange(BaseModel):
    """A single sync change."""

    change_type: str  # "document", "progress", "annotation", "kanban"
    operation: str  # "upsert", "delete"
    data: dict[str, Any]
    vector_clock: dict[str, int]
    timestamp: datetime = Field(default_factory=datetime.now)


class SyncPullRequest(BaseModel):
    """Request to pull changes."""

    device_id: str
    since: dict[str, int] = Field(default_factory=dict)


class SyncPullResponse(BaseModel):
    """Response with changes since a vector clock."""

    changes: list[SyncChange]
    current_clock: dict[str, int]


class SyncPushRequest(BaseModel):
    """Request to push changes."""

    device_id: str
    changes: list[SyncChange]


class SyncPushResponse(BaseModel):
    """Response after pushing changes."""

    accepted: int
    conflicts: list[dict[str, Any]]
    new_clock: dict[str, int]


def get_sync_path() -> Path:
    """Get path to sync data storage."""
    path = settings.library_path / ".sync"
    path.mkdir(parents=True, exist_ok=True)
    return path


def get_server_id() -> str:
    """Get or create a stable server ID."""
    id_path = get_sync_path() / "server_id"
    if id_path.exists():
        return id_path.read_text().strip()

    server_id = hashlib.sha256(str(datetime.now()).encode()).hexdigest()[:12]
    id_path.write_text(server_id)
    return server_id


def load_vector_clock() -> VectorClock:
    """Load the current vector clock."""
    clock_path = get_sync_path() / "vector_clock.json"
    if clock_path.exists():
        with open(clock_path) as f:
            data = json.load(f)
        return VectorClock(clocks=data)
    return VectorClock()


def save_vector_clock(clock: VectorClock) -> None:
    """Save the vector clock."""
    clock_path = get_sync_path() / "vector_clock.json"
    with open(clock_path, "w") as f:
        json.dump(clock.clocks, f)


def load_change_log() -> list[SyncChange]:
    """Load the change log."""
    log_path = get_sync_path() / "change_log.json"
    if log_path.exists():
        with open(log_path) as f:
            data = json.load(f)
        return [SyncChange(**c) for c in data]
    return []


def append_change_log(change: SyncChange) -> None:
    """Append a change to the log."""
    log_path = get_sync_path() / "change_log.json"
    changes = load_change_log()
    changes.append(change)

    # Keep only last 1000 changes
    if len(changes) > 1000:
        changes = changes[-1000:]

    with open(log_path, "w") as f:
        json.dump([c.model_dump(mode="json") for c in changes], f, default=str)


@router.get("/status", response_model=SyncStatus)
async def get_sync_status() -> SyncStatus:
    """Get current sync status."""
    clock = load_vector_clock()
    changes = load_change_log()

    # Find last sync time
    last_sync = None
    if changes:
        last_sync = changes[-1].timestamp

    return SyncStatus(
        server_id=get_server_id(),
        vector_clock=clock.clocks,
        last_sync=last_sync,
        pending_changes=len(changes),
    )


@router.post("/pull", response_model=SyncPullResponse)
async def pull_changes(request: SyncPullRequest) -> SyncPullResponse:
    """
    Pull changes since a given vector clock.

    Returns all changes that happened after the client's known state.
    """
    since_clock = VectorClock(clocks=request.since)
    all_changes = load_change_log()
    current_clock = load_vector_clock()

    # Filter changes that are after the client's clock
    new_changes = []
    for change in all_changes:
        change_clock = VectorClock(clocks=change.vector_clock)
        if not since_clock.is_after(change_clock):
            new_changes.append(change)

    logger.info(
        f"Pull from {request.device_id}: {len(new_changes)} changes "
        f"(since {request.since})"
    )

    return SyncPullResponse(
        changes=new_changes,
        current_clock=current_clock.clocks,
    )


@router.post("/push", response_model=SyncPushResponse)
async def push_changes(request: SyncPushRequest) -> SyncPushResponse:
    """
    Push changes from a device.

    Merges changes with the server state using vector clocks.
    """
    clock = load_vector_clock()
    accepted = 0
    conflicts: list[dict[str, Any]] = []

    for change in request.changes:
        change_clock = VectorClock(clocks=change.vector_clock)

        # Simple conflict detection: if change clock is not after current
        # For Phase 1, we use last-write-wins
        if not change_clock.is_after(clock):
            # Potential conflict - for now, accept anyway (LWW)
            logger.warning(f"Potential conflict for change: {change.change_type}")

        # Update vector clock
        clock.merge(change_clock)
        clock.increment(request.device_id)

        # Update change with new clock
        change.vector_clock = clock.clocks.copy()

        # Append to log
        append_change_log(change)
        accepted += 1

    save_vector_clock(clock)

    logger.info(
        f"Push from {request.device_id}: accepted {accepted} changes, "
        f"{len(conflicts)} conflicts"
    )

    return SyncPushResponse(
        accepted=accepted,
        conflicts=conflicts,
        new_clock=clock.clocks,
    )


@router.post("/register")
async def register_device(
    device_id: str = Query(..., description="Unique device ID"),
    device_name: str = Query(..., description="Human-readable device name"),
) -> dict[str, Any]:
    """
    Register a new device for sync.

    In Phase 1, this just acknowledges the device.
    Phase 2 will add proper key exchange.
    """
    devices_path = get_sync_path() / "devices.json"

    devices: dict[str, dict[str, Any]] = {}
    if devices_path.exists():
        with open(devices_path) as f:
            devices = json.load(f)

    devices[device_id] = {
        "name": device_name,
        "registered_at": datetime.now().isoformat(),
        "last_seen": datetime.now().isoformat(),
    }

    with open(devices_path, "w") as f:
        json.dump(devices, f, indent=2)

    return {
        "status": "registered",
        "device_id": device_id,
        "server_id": get_server_id(),
    }


@router.get("/devices")
async def list_devices() -> dict[str, dict[str, Any]]:
    """List all registered devices."""
    devices_path = get_sync_path() / "devices.json"

    if devices_path.exists():
        with open(devices_path) as f:
            return json.load(f)

    return {}
