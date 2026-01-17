"""
Artist-OS Adapters Module

This module contains the I/O adapters that connect the pure core
to the outside world. Following hexagonal architecture:

1. File system adapter - reading/writing documents
2. Display adapter - rendering to e-ink devices
3. Network adapter - sync protocol implementation
4. Storage adapter - database operations

Adapters implement the ports defined by the core.
"""

# Adapters will contain:
# - FileSystemAdapter
# - DisplayAdapter
# - SyncAdapter
# - StorageAdapter

__all__ = []
