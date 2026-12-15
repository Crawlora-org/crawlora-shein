"""Typed SHEIN client for the Crawlora hosted API."""

from .platform import SheinClient, AsyncSheinClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = SheinClient
AsyncClient = AsyncSheinClient
__version__ = '0.1.0'
DISPLAY_NAME = 'SHEIN'
PLATFORM = 'shein'
CONTRACT_REVISION = 'sha256:4823115ab29bffca2ac3b7a9121e454b631d9f0527a7a5787fcc83587917f954'

__all__ = [
    "SheinClient", "AsyncSheinClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
