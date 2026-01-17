"""
Plain Text Rendering for E-Ink Displays

Renders plain text content as images optimized for e-ink.
Useful for quick notes, notifications, and status displays.
"""

from PIL import Image, ImageDraw, ImageFont


def get_font(size: int = 14, bold: bool = False) -> ImageFont.FreeTypeFont:
    """Get a font for text rendering."""
    font_paths = [
        "/System/Library/Fonts/Helvetica.ttc",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/TTF/DejaVuSans.ttf",
        "C:\\Windows\\Fonts\\arial.ttf",
    ]

    if bold:
        bold_paths = [
            "/System/Library/Fonts/Helvetica.ttc",
            "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
            "/usr/share/fonts/TTF/DejaVuSans-Bold.ttf",
            "C:\\Windows\\Fonts\\arialbd.ttf",
        ]
        font_paths = bold_paths + font_paths

    for font_path in font_paths:
        try:
            return ImageFont.truetype(font_path, size)
        except (OSError, IOError):
            continue

    return ImageFont.load_default()


def wrap_text(
    text: str,
    font: ImageFont.FreeTypeFont,
    max_width: int,
) -> list[str]:
    """Wrap text to fit within a maximum width."""
    words = text.split()
    lines: list[str] = []
    current_line: list[str] = []

    for word in words:
        test_line = " ".join(current_line + [word])
        bbox = font.getbbox(test_line)
        width = bbox[2] - bbox[0]

        if width <= max_width:
            current_line.append(word)
        else:
            if current_line:
                lines.append(" ".join(current_line))
            current_line = [word]

    if current_line:
        lines.append(" ".join(current_line))

    return lines


def render_text_page(
    text: str,
    width: int = 800,
    height: int = 600,
    font_size: int = 14,
    title: str | None = None,
    margin: int = 20,
    line_spacing: float = 1.4,
) -> Image.Image:
    """
    Render plain text as a PIL Image.

    Args:
        text: Text content to render
        width: Image width in pixels
        height: Image height in pixels
        font_size: Body font size in points
        title: Optional title (rendered larger, bold)
        margin: Page margin in pixels
        line_spacing: Line height multiplier

    Returns:
        Grayscale PIL Image
    """
    # Create white background
    image = Image.new("L", (width, height), 255)
    draw = ImageDraw.Draw(image)

    # Get fonts
    body_font = get_font(font_size)
    title_font = get_font(int(font_size * 1.4), bold=True)

    content_width = width - (2 * margin)
    line_height = int(font_size * line_spacing)
    y = margin

    # Render title if provided
    if title:
        title_lines = wrap_text(title, title_font, content_width)
        title_line_height = int(font_size * 1.4 * line_spacing)

        for line in title_lines:
            draw.text((margin, y), line, font=title_font, fill=0)
            y += title_line_height

        # Add spacing after title
        y += line_height

        # Draw separator line
        draw.line([(margin, y), (width - margin, y)], fill=0, width=1)
        y += line_height

    # Wrap and render body text
    body_lines = wrap_text(text, body_font, content_width)

    for line in body_lines:
        if y + line_height > height - margin:
            # Page full, could paginate here
            break
        draw.text((margin, y), line, font=body_font, fill=0)
        y += line_height

    return image


def render_notification(
    title: str,
    body: str,
    width: int = 400,
    height: int = 300,
    icon: str | None = None,
) -> Image.Image:
    """
    Render a notification card.

    Designed for quick glances on e-ink devices.
    """
    image = Image.new("L", (width, height), 255)
    draw = ImageDraw.Draw(image)

    margin = 16
    title_font = get_font(18, bold=True)
    body_font = get_font(14)

    # Draw border
    draw.rectangle(
        [(0, 0), (width - 1, height - 1)],
        outline=0,
        width=2,
    )

    y = margin

    # Icon placeholder (if provided)
    if icon:
        # Simple text icon for now
        icon_font = get_font(24)
        draw.text((margin, y), icon, font=icon_font, fill=0)
        icon_width = 40
        title_x = margin + icon_width
    else:
        title_x = margin

    # Title
    content_width = width - (2 * margin) - (40 if icon else 0)
    title_lines = wrap_text(title, title_font, content_width)

    for line in title_lines[:2]:  # Max 2 lines for title
        draw.text((title_x, y), line, font=title_font, fill=0)
        y += int(18 * 1.3)

    y += 8  # Spacing

    # Body
    body_lines = wrap_text(body, body_font, width - (2 * margin))
    max_body_lines = (height - y - margin) // int(14 * 1.4)

    for line in body_lines[:max_body_lines]:
        draw.text((margin, y), line, font=body_font, fill=0)
        y += int(14 * 1.4)

    return image


def render_status_bar(
    items: list[tuple[str, str]],
    width: int = 800,
    height: int = 32,
) -> Image.Image:
    """
    Render a status bar with key-value pairs.

    Args:
        items: List of (label, value) tuples
        width: Bar width
        height: Bar height

    Returns:
        Status bar image
    """
    image = Image.new("L", (width, height), 255)
    draw = ImageDraw.Draw(image)

    font = get_font(12)
    margin = 8

    # Draw top border
    draw.line([(0, 0), (width, 0)], fill=0, width=1)

    # Calculate item spacing
    item_count = len(items)
    if item_count == 0:
        return image

    item_width = width // item_count
    x = 0

    for label, value in items:
        text = f"{label}: {value}"
        bbox = font.getbbox(text)
        text_width = bbox[2] - bbox[0]

        # Center text in segment
        text_x = x + (item_width - text_width) // 2
        text_y = (height - 12) // 2

        draw.text((text_x, text_y), text, font=font, fill=0)

        # Draw separator
        x += item_width
        if x < width:
            draw.line([(x, 4), (x, height - 4)], fill=128, width=1)

    return image
