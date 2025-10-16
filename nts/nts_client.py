"""
NTS Radio API Client
A Python library for interacting with the NTS Radio API (v2)
"""

from typing import Optional
import requests
from .models import LiveBroadcastsResponse, MixtapesResponse


class NTSClient:
    """
    Client for interacting with the NTS Radio API.
    
    Example:
        >>> client = NTSClient()
        >>> live = client.get_live_broadcasts()
        >>> print(live.results[0].now.broadcast_title)
    """
    
    BASE_URL = "https://www.nts.live/api/v2"
    
    def __init__(self, timeout: int = 30):
        """
        Initialize the NTS API client.
        
        Args:
            timeout: Request timeout in seconds (default: 30)
        """
        self.timeout = timeout
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'NTS-Python-Client/1.0'
        })
    
    def _make_request(self, endpoint: str) -> dict:
        """
        Make a GET request to the NTS API.
        
        Args:
            endpoint: The API endpoint path (e.g., '/live')
            
        Returns:
            Parsed JSON response as dictionary
            
        Raises:
            requests.exceptions.RequestException: If the request fails
        """
        url = f"{self.BASE_URL}{endpoint}"
        response = self.session.get(url, timeout=self.timeout)
        response.raise_for_status()
        return response.json()
    
    def get_live_broadcasts(self) -> LiveBroadcastsResponse:
        """
        Retrieve information about currently playing and upcoming shows.
        
        Returns:
            LiveBroadcastsResponse containing all live channels and their schedules
            
        Example:
            >>> client = NTSClient()
            >>> live = client.get_live_broadcasts()
            >>> for channel in live.results:
            ...     print(f"Channel {channel.channel_name}: {channel.now.broadcast_title}")
        """
        data = self._make_request('/live')
        return LiveBroadcastsResponse.from_dict(data)
    
    def get_mixtapes(self) -> MixtapesResponse:
        """
        Retrieve metadata for NTS's pre-curated infinite mixtapes.
        
        Returns:
            MixtapesResponse containing all available mixtapes
            
        Example:
            >>> client = NTSClient()
            >>> mixtapes = client.get_mixtapes()
            >>> for mixtape in mixtapes.results:
            ...     print(f"{mixtape.title}: {mixtape.audio_stream_endpoint}")
        """
        data = self._make_request('/mixtapes')
        return MixtapesResponse.from_dict(data)
    
    def close(self):
        """Close the HTTP session."""
        self.session.close()
    
    def __enter__(self):
        """Context manager entry."""
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit."""
        self.close()
