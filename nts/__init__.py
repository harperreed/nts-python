# ABOUTME: Package initialization - exports the main NTS API client and data models.
# ABOUTME: This file makes the nts package importable and provides convenient top-level imports.

"""
NTS Radio API Client
A Python library for interacting with the NTS Radio API (v2)
"""

__version__ = "0.1.0"

from .nts_client import NTSClient
from .models import (
    LiveBroadcastsResponse,
    MixtapesResponse,
    Channel,
    Broadcast,
    BroadcastDetails,
    Mixtape,
    Media,
    Link,
)
from .exceptions import (
    NTSException,
    NTSAPIError,
    NTSConnectionError,
    NTSTimeoutError,
    NTSParseError,
)

__all__ = [
    "NTSClient",
    "LiveBroadcastsResponse",
    "MixtapesResponse",
    "Channel",
    "Broadcast",
    "BroadcastDetails",
    "Mixtape",
    "Media",
    "Link",
    "NTSException",
    "NTSAPIError",
    "NTSConnectionError",
    "NTSTimeoutError",
    "NTSParseError",
]
