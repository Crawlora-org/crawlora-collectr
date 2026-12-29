"""Typed Collectr client for the Crawlora hosted API."""

from .platform import CollectrClient, AsyncCollectrClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = CollectrClient
AsyncClient = AsyncCollectrClient
__version__ = '0.1.0'
DISPLAY_NAME = 'Collectr'
PLATFORM = 'collectr'
CONTRACT_REVISION = 'sha256:c66fdf887fb9885f82df76e2abce7a7405731a6524e4b052f467740cd0fe51b1'

__all__ = [
    "CollectrClient", "AsyncCollectrClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
