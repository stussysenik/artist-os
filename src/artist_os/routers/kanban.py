"""
Kanban Router

API endpoints for task/kanban board management.
Follows local-first principles - all data stored locally.
"""

import json
import logging
import uuid
from datetime import datetime
from pathlib import Path
from typing import Literal

from fastapi import APIRouter, HTTPException, Query
from pydantic import BaseModel, Field

from artist_os.config import settings

logger = logging.getLogger(__name__)

router = APIRouter()

# Column types for kanban boards
ColumnType = Literal["backlog", "active", "review", "done"]


class KanbanCard(BaseModel):
    """A task card on a kanban board."""

    id: str = Field(default_factory=lambda: str(uuid.uuid4())[:8])
    title: str
    description: str = ""
    column: ColumnType = "backlog"
    tags: list[str] = Field(default_factory=list)
    sort_order: float = 0.0  # Fractional indexing for ordering
    created_at: datetime = Field(default_factory=datetime.now)
    modified_at: datetime = Field(default_factory=datetime.now)
    due_date: datetime | None = None


class KanbanBoard(BaseModel):
    """A kanban board containing cards."""

    id: str = Field(default_factory=lambda: str(uuid.uuid4())[:8])
    name: str
    description: str = ""
    cards: list[KanbanCard] = Field(default_factory=list)
    created_at: datetime = Field(default_factory=datetime.now)
    modified_at: datetime = Field(default_factory=datetime.now)


class CreateCardRequest(BaseModel):
    """Request to create a new card."""

    title: str
    description: str = ""
    column: ColumnType = "backlog"
    tags: list[str] = Field(default_factory=list)


class MoveCardRequest(BaseModel):
    """Request to move a card to a different column."""

    column: ColumnType
    position: int | None = None  # Position within column


def get_boards_path() -> Path:
    """Get the path to kanban boards storage."""
    path = settings.library_path / ".kanban"
    path.mkdir(parents=True, exist_ok=True)
    return path


def load_board(board_id: str) -> KanbanBoard:
    """Load a board from disk."""
    path = get_boards_path() / f"{board_id}.json"
    if not path.exists():
        raise HTTPException(status_code=404, detail=f"Board not found: {board_id}")

    with open(path) as f:
        data = json.load(f)

    return KanbanBoard(**data)


def save_board(board: KanbanBoard) -> None:
    """Save a board to disk."""
    path = get_boards_path() / f"{board.id}.json"
    with open(path, "w") as f:
        json.dump(board.model_dump(mode="json"), f, indent=2, default=str)


@router.get("/boards")
async def list_boards() -> list[dict]:
    """List all kanban boards."""
    boards_path = get_boards_path()
    boards = []

    for path in boards_path.glob("*.json"):
        try:
            with open(path) as f:
                data = json.load(f)
            boards.append({
                "id": data["id"],
                "name": data["name"],
                "card_count": len(data.get("cards", [])),
                "modified_at": data.get("modified_at"),
            })
        except Exception as e:
            logger.warning(f"Failed to load board {path}: {e}")

    return boards


@router.post("/boards")
async def create_board(
    name: str = Query(..., description="Board name"),
    description: str = Query("", description="Board description"),
) -> KanbanBoard:
    """Create a new kanban board."""
    board = KanbanBoard(name=name, description=description)
    save_board(board)
    return board


@router.get("/boards/{board_id}")
async def get_board(board_id: str) -> KanbanBoard:
    """Get a specific board with all its cards."""
    return load_board(board_id)


@router.delete("/boards/{board_id}")
async def delete_board(board_id: str) -> dict[str, str]:
    """Delete a board."""
    path = get_boards_path() / f"{board_id}.json"
    if not path.exists():
        raise HTTPException(status_code=404, detail="Board not found")

    path.unlink()
    return {"status": "deleted", "board_id": board_id}


@router.get("/boards/{board_id}/columns")
async def get_board_columns(board_id: str) -> dict[str, list[KanbanCard]]:
    """Get cards organized by column."""
    board = load_board(board_id)

    columns: dict[str, list[KanbanCard]] = {
        "backlog": [],
        "active": [],
        "review": [],
        "done": [],
    }

    for card in board.cards:
        columns[card.column].append(card)

    # Sort each column by sort_order
    for column in columns.values():
        column.sort(key=lambda c: c.sort_order)

    return columns


@router.post("/boards/{board_id}/cards")
async def create_card(
    board_id: str,
    request: CreateCardRequest,
) -> KanbanCard:
    """Create a new card on a board."""
    board = load_board(board_id)

    # Calculate sort_order (append to end of column)
    column_cards = [c for c in board.cards if c.column == request.column]
    max_order = max((c.sort_order for c in column_cards), default=0.0)

    card = KanbanCard(
        title=request.title,
        description=request.description,
        column=request.column,
        tags=request.tags,
        sort_order=max_order + 1.0,
    )

    board.cards.append(card)
    board.modified_at = datetime.now()
    save_board(board)

    return card


@router.get("/boards/{board_id}/cards/{card_id}")
async def get_card(board_id: str, card_id: str) -> KanbanCard:
    """Get a specific card."""
    board = load_board(board_id)

    for card in board.cards:
        if card.id == card_id:
            return card

    raise HTTPException(status_code=404, detail="Card not found")


@router.patch("/boards/{board_id}/cards/{card_id}")
async def update_card(
    board_id: str,
    card_id: str,
    title: str | None = None,
    description: str | None = None,
    tags: list[str] | None = None,
    due_date: datetime | None = None,
) -> KanbanCard:
    """Update a card's content."""
    board = load_board(board_id)

    for card in board.cards:
        if card.id == card_id:
            if title is not None:
                card.title = title
            if description is not None:
                card.description = description
            if tags is not None:
                card.tags = tags
            if due_date is not None:
                card.due_date = due_date
            card.modified_at = datetime.now()
            board.modified_at = datetime.now()
            save_board(board)
            return card

    raise HTTPException(status_code=404, detail="Card not found")


@router.post("/boards/{board_id}/cards/{card_id}/move")
async def move_card(
    board_id: str,
    card_id: str,
    request: MoveCardRequest,
) -> KanbanCard:
    """Move a card to a different column or position."""
    board = load_board(board_id)

    target_card = None
    for card in board.cards:
        if card.id == card_id:
            target_card = card
            break

    if not target_card:
        raise HTTPException(status_code=404, detail="Card not found")

    # Update column
    target_card.column = request.column

    # Calculate new sort_order
    column_cards = sorted(
        [c for c in board.cards if c.column == request.column and c.id != card_id],
        key=lambda c: c.sort_order,
    )

    if request.position is None or request.position >= len(column_cards):
        # Append to end
        max_order = max((c.sort_order for c in column_cards), default=0.0)
        target_card.sort_order = max_order + 1.0
    elif request.position == 0:
        # Insert at beginning
        min_order = min((c.sort_order for c in column_cards), default=1.0)
        target_card.sort_order = min_order - 1.0
    else:
        # Insert between two cards (fractional indexing)
        prev_card = column_cards[request.position - 1]
        next_card = column_cards[request.position]
        target_card.sort_order = (prev_card.sort_order + next_card.sort_order) / 2

    target_card.modified_at = datetime.now()
    board.modified_at = datetime.now()
    save_board(board)

    return target_card


@router.delete("/boards/{board_id}/cards/{card_id}")
async def delete_card(board_id: str, card_id: str) -> dict[str, str]:
    """Delete a card from a board."""
    board = load_board(board_id)

    for i, card in enumerate(board.cards):
        if card.id == card_id:
            board.cards.pop(i)
            board.modified_at = datetime.now()
            save_board(board)
            return {"status": "deleted", "card_id": card_id}

    raise HTTPException(status_code=404, detail="Card not found")
