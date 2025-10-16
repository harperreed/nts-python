"""
Custom exceptions for the NTS API client
"""


class NTSException(Exception):
    """Base exception for all NTS API errors."""
    pass


class NTSAPIError(NTSException):
    """Raised when the API returns an error response."""
    
    def __init__(self, message: str, status_code: int = None):
        self.status_code = status_code
        super().__init__(message)


class NTSConnectionError(NTSException):
    """Raised when there's a connection error to the API."""
    pass


class NTSTimeoutError(NTSException):
    """Raised when a request to the API times out."""
    pass


class NTSParseError(NTSException):
    """Raised when unable to parse the API response."""
    pass
