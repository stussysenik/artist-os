"""
Kanban Board Rendering for E-Ink Displays

Renders kanban boards as images optimized for e-ink.
Follows the UI principles: high contrast, no animations,
information-dense layouts.
"""

import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

from artist_os.config import settings


def get_font(size: int = 12, bold: bool = False) -> ImageFont.FreeTypeFont:
    """Get a font for text rendering."""
    font_paths = [
        "/System/Library/Fonts/Helvetica.ttc",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/TTF/DejaVuSans.ttf",
        "C:\\Windows\\Fonts\\arial.ttf",
    ]

    for font_path in font_paths:
        try:
            return ImageFont.truetype(font_path, size)
        except (OSError, IOError):
            continue

    return ImageFont.load_default()


def truncate_text(text: str, font: ImageFont.FreeTypeFont, max_width: int) -> str:
    """Truncate text to fit within max_width, adding ellipsis if needed."""
    if not text:
        return ""

    bbox = font.getbbox(text)
    if bbox[2] - bbox[0] <= max_width:
        return text

    # Binary search for the right length
    ellipsis = "..."
    ellipsis_width = font.getbbox(ellipsis)[2]

    for i in range(len(text), 0, -1):
        truncated = text[:i] + ellipsis
        bbox = font.getbbox(truncated)
        if bbox[2] - bbox[0] <= max_width:
            return truncated

    return ellipsis


def render_kanban_board(
    board_id: str,
    width: int = 800,
    height: int = 600,
    selected_card_id: str | None = None,
) -> Image.Image:
    """
    Render a kanban board as a PIL Image.

    Args:
        board_id: ID of the board to render
        width: Image width in pixels
        height: Image height in pixels
        selected_card_id: ID of the currently selected card (highlighted)

    Returns:
        Grayscale PIL Image of the board
    """
    # Load board data
    boards_path = settings.library_path / ".kanban"
    board_path = boards_path / f"{board_id}.json"

    if not board_path.exists():
        raise FileNotFoundError(f"Board not found: {board_id}")

    with open(board_path) as f:
        board_data = json.load(f)

    # Create image
    image = Image.new("L", (width, height), 255)
    draw = ImageDraw.Draw(image)

    # Fonts
    title_font = get_font(16, bold=True)
    header_font = get_font(12, bold=True)
    card_font = get_font(11)
    tag_font = get_font(9)

    # Layout constants
    margin = 8
    header_height = 40
    column_header_height = 24
    card_height = 48
    card_margin = 4
    card_padding = 6

    # Draw board title
    title = board_data.get("name", "Untitled Board")
    draw.text((margin, margin), title, font=title_font, fill=0)

    # Draw horizontal line under title
    y = header_height - 4
    draw.line([(0, y), (width, y)], fill=0, width=1)

    # Calculate column dimensions
    columns = ["backlog", "active", "review", "done"]
    column_labels = ["BACKLOG", "ACTIVE", "REVIEW", "DONE"]
    column_count = len(columns)
    column_width = (width - margin) // column_count

    # Organize cards by column
    cards_by_column: dict[str, list] = {col: [] for col in columns}
    for card in board_data.get("cards", []):
        col = card.get("column", "backlog")
        if col in cards_by_column:
            cards_by_column[col].append(card)

    # Sort cards by sort_order
    for col in columns:
        cards_by_column[col].sort(key=lambda c: c.get("sort_order", 0))

    # Draw columns
    x = 0
    content_start_y = header_height + column_header_height

    for i, (col, label) in enumerate(zip(columns, column_labels)):
        # Column header
        header_y = header_height + 4

        # Header background (light gray)
        draw.rectangle(
            [(x, header_height), (x + column_width - 1, header_height + column_header_height)],
            fill=240,
        )

        # Header text (centered)
        bbox = header_font.getbbox(label)
        text_width = bbox[2] - bbox[0]
        text_x = x + (column_width - text_width) // 2
        draw.text((text_x, header_y), label, font=header_font, fill=0)

        # Card count
        count = len(cards_by_column[col])
        count_text = f"({count})"
        count_bbox = tag_font.getbbox(count_text)
        count_x = x + column_width - (count_bbox[2] - count_bbox[0]) - margin
        draw.text((count_x, header_y + 2), count_text, font=tag_font, fill=100)

        # Draw cards
        card_y = content_start_y + card_margin
        max_cards = (height - content_start_y - margin) // (card_height + card_margin)

        for card_idx, card in enumerate(cards_by_column[col][:max_cards]):
            card_x = x + card_margin
            card_w = column_width - (2 * card_margin)
            card_h = card_height

            # Determine if selected
            is_selected = card.get("id") == selected_card_id

            # Card background
            if is_selected:
                # Inverted for selection
                draw.rectangle(
                    [(card_x, card_y), (card_x + card_w, card_y + card_h)],
                    fill=0,
                )
                text_color = 255
            else:
                # Normal card with border
                draw.rectangle(
                    [(card_x, card_y), (card_x + card_w, card_y + card_h)],
                    fill=255,
                    outline=0,
                    width=1,
                )
                text_color = 0

            # Card title
            card_title = card.get("title", "Untitled")
            card_title = truncate_text(card_title, card_font, card_w - 2 * card_padding)
            draw.text(
                (card_x + card_padding, card_y + card_padding),
                card_title,
                font=card_font,
                fill=text_color,
            )

            # Tags (if any)
            tags = card.get("tags", [])
            if tags:
                tag_y = card_y + card_padding + 16
                tag_x = card_x + card_padding
                for tag in tags[:3]:  # Max 3 tags shown
                    tag_text = f"#{tag}"
                    tag_bbox = tag_font.getbbox(tag_text)
                    tag_width = tag_bbox[2] - tag_bbox[0]

                    if tag_x + tag_width > card_x + card_w - card_padding:
                        break

                    draw.text(
                        (tag_x, tag_y),
                        tag_text,
                        font=tag_font,
                        fill=text_color if is_selected else 100,
                    )
                    tag_x += tag_width + 8

            card_y += card_height + card_margin

        # Show "more" indicator if cards were truncated
        if len(cards_by_column[col]) > max_cards:
            more_count = len(cards_by_column[col]) - max_cards
            more_text = f"+{more_count} more"
            draw.text(
                (x + card_margin + card_padding, card_y),
                more_text,
                font=tag_font,
                fill=100,
            )

        # Column separator
        sep_x = x + column_width - 1
        if i < column_count - 1:
            draw.line(
                [(sep_x, header_height), (sep_x, height)],
                fill=200,
                width=1,
            )

        x += column_width

    return image


def render_kanban_card_detail(
    board_id: str,
    card_id: str,
    width: int = 400,
    height: int = 300,
) -> Image.Image:
    """
    Render a detailed view of a single kanban card.

    Args:
        board_id: ID of the board
        card_id: ID of the card to render
        width: Image width
        height: Image height

    Returns:
        Grayscale PIL Image of the card detail
    """
    # Load board data
    boards_path = settings.library_path / ".kanban"
    board_path = boards_path / f"{board_id}.json"

    if not board_path.exists():
        raise FileNotFoundError(f"Board not found: {board_id}")

    with open(board_path) as f:
        board_data = json.load(f)

    # Find the card
    card = None
    for c in board_data.get("cards", []):
        if c.get("id") == card_id:
            card = c
            break

    if not card:
        raise FileNotFoundError(f"Card not found: {card_id}")

    # Create image
    image = Image.new("L", (width, height), 255)
    draw = ImageDraw.Draw(image)

    # Fonts
    title_font = get_font(16, bold=True)
    body_font = get_font(12)
    meta_font = get_font(10)

    margin = 16
    y = margin

    # Draw border
    draw.rectangle([(0, 0), (width - 1, height - 1)], outline=0, width=2)

    # Title
    title = card.get("title", "Untitled")
    draw.text((margin, y), title, font=title_font, fill=0)
    y += 24

    # Column badge
    column = card.get("column", "backlog").upper()
    badge_bbox = meta_font.getbbox(column)
    badge_w = badge_bbox[2] - badge_bbox[0] + 8
    badge_h = badge_bbox[3] - badge_bbox[1] + 4
    draw.rectangle([(margin, y), (margin + badge_w, y + badge_h)], fill=220)
    draw.text((margin + 4, y + 2), column, font=meta_font, fill=0)
    y += badge_h + 12

    # Separator
    draw.line([(margin, y), (width - margin, y)], fill=200, width=1)
    y += 12

    # Description
    description = card.get("description", "No description")
    if description:
        # Simple word wrap
        words = description.split()
        lines = []
        current_line = []
        content_width = width - 2 * margin

        for word in words:
            test_line = " ".join(current_line + [word])
            if body_font.getbbox(test_line)[2] <= content_width:
                current_line.append(word)
            else:
                if current_line:
                    lines.append(" ".join(current_line))
                current_line = [word]
        if current_line:
            lines.append(" ".join(current_line))

        for line in lines[:6]:  # Max 6 lines
            draw.text((margin, y), line, font=body_font, fill=0)
            y += 18

    # Tags
    y = height - margin - 20
    tags = card.get("tags", [])
    if tags:
        tag_x = margin
        for tag in tags:
            tag_text = f"#{tag}"
            tag_bbox = meta_font.getbbox(tag_text)
            draw.text((tag_x, y), tag_text, font=meta_font, fill=100)
            tag_x += tag_bbox[2] - tag_bbox[0] + 12

    return image
