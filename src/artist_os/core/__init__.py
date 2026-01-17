"""
Artist-OS Core Module

This module contains the pure business logic with no I/O or side effects.
Following hexagonal architecture, everything here should be:

1. Pure functions (same input -> same output)
2. No external dependencies (no file I/O, no network)
3. Fully testable without mocks

This is where the "spec-driven" logic lives.
"""

# Core will contain:
# - Canvas state management
# - CRDT merge logic
# - Document models
# - Sync conflict resolution

__all__ = []
