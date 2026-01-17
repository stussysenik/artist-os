"""
Artist-OS Configuration

Environment-based configuration following 12-factor app principles.
All settings can be overridden via environment variables.
"""

from pathlib import Path
from typing import Literal

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings with environment variable support."""

    model_config = SettingsConfigDict(
        env_prefix="ARTIST_OS_",
        env_file=".env",
        env_file_encoding="utf-8",
    )

    # Server
    host: str = "0.0.0.0"
    port: int = 8080
    debug: bool = False

    # Paths
    library_path: Path = Path.home() / "artist-os-library"
    cache_path: Path = Path.home() / ".cache" / "artist-os"

    # Display settings (default for common e-ink devices)
    display_width: int = 800
    display_height: int = 600
    display_dpi: int = 200
    display_mode: Literal["1bit", "4bit", "8bit"] = "1bit"

    # Rendering
    default_font_size: int = 12
    default_margin: int = 20
    dither_algorithm: Literal["floyd_steinberg", "ordered", "none"] = "floyd_steinberg"

    # Sync
    sync_enabled: bool = True
    sync_interval_seconds: int = 300


# Global settings instance
settings = Settings()


# Device presets for common e-ink devices
DEVICE_PRESETS: dict[str, dict[str, int]] = {
    "xteink_x4": {
        "width": 480,
        "height": 800,
        "dpi": 200,
    },
    "kobo_libra2": {
        "width": 1264,
        "height": 1680,
        "dpi": 300,
    },
    "open_book_touch": {
        "width": 400,
        "height": 300,
        "dpi": 168,
    },
    "inkplate_6_motion": {
        "width": 1024,
        "height": 758,
        "dpi": 212,
    },
    "remarkable_2": {
        "width": 1404,
        "height": 1872,
        "dpi": 226,
    },
}


def get_device_config(device: str) -> dict[str, int]:
    """Get display configuration for a known device."""
    if device in DEVICE_PRESETS:
        return DEVICE_PRESETS[device]
    # Return default settings
    return {
        "width": settings.display_width,
        "height": settings.display_height,
        "dpi": settings.display_dpi,
    }
