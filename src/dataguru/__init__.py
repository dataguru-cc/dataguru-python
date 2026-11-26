"""Official Python client for the DataGuru API (https://dataguru.cc)."""
from ._version import __version__
from .client import DataGuru
from .errors import (
    APIError,
    AuthenticationError,
    ConflictError,
    DataGuruError,
    InsufficientBalanceError,
    JobFailedError,
    NotFoundError,
    RateLimitError,
    ServerError,
    TimeoutError,
    ValidationError,
)

__all__ = [
    "DataGuru",
    "DataGuruError",
    "APIError",
    "AuthenticationError",
    "ConflictError",
    "InsufficientBalanceError",
    "JobFailedError",
    "NotFoundError",
    "RateLimitError",
    "ServerError",
    "TimeoutError",
    "ValidationError",
    "__version__",
]
