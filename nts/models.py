"""
Data models for NTS API responses
"""

from dataclasses import dataclass, field
from typing import List, Dict, Optional, Any
from datetime import datetime


@dataclass
class Link:
    """Hypermedia link for navigation and resource references."""
    href: str
    rel: str
    type: Optional[str] = None
    
    @classmethod
    def from_dict(cls, data: dict) -> 'Link':
        return cls(
            href=data.get('href', ''),
            rel=data.get('rel', ''),
            type=data.get('type')
        )


@dataclass
class Media:
    """Image URLs for artwork at various resolutions."""
    background_large: Optional[str] = None
    background_medium_large: Optional[str] = None
    picture_large: Optional[str] = None
    picture_medium_large: Optional[str] = None
    picture_medium: Optional[str] = None
    picture_small: Optional[str] = None
    picture_thumb: Optional[str] = None
    
    @classmethod
    def from_dict(cls, data: dict) -> 'Media':
        return cls(
            background_large=data.get('background_large'),
            background_medium_large=data.get('background_medium_large'),
            picture_large=data.get('picture_large'),
            picture_medium_large=data.get('picture_medium_large'),
            picture_medium=data.get('picture_medium'),
            picture_small=data.get('picture_small'),
            picture_thumb=data.get('picture_thumb')
        )


@dataclass
class BroadcastDetails:
    """Rich metadata about a show/episode."""
    status: Optional[str] = None
    updated: Optional[str] = None
    name: Optional[str] = None
    description: Optional[str] = None
    description_html: Optional[str] = None
    external_links: List[str] = field(default_factory=list)
    location_short: Optional[str] = None
    location_long: Optional[str] = None
    media: Optional[Media] = None
    episode_alias: Optional[str] = None
    show_alias: Optional[str] = None
    broadcast: Optional[str] = None
    mixcloud: Optional[str] = None
    
    @classmethod
    def from_dict(cls, data: dict) -> 'BroadcastDetails':
        media_data = data.get('media')
        return cls(
            status=data.get('status'),
            updated=data.get('updated'),
            name=data.get('name'),
            description=data.get('description'),
            description_html=data.get('description_html'),
            external_links=data.get('external_links', []),
            location_short=data.get('location_short'),
            location_long=data.get('location_long'),
            media=Media.from_dict(media_data) if media_data else None,
            episode_alias=data.get('episode_alias'),
            show_alias=data.get('show_alias'),
            broadcast=data.get('broadcast'),
            mixcloud=data.get('mixcloud')
        )


@dataclass
class Broadcast:
    """Represents a scheduled program or show."""
    broadcast_title: str
    start_timestamp: str
    end_timestamp: str
    links: List[Link] = field(default_factory=list)
    embeds: Dict[str, Any] = field(default_factory=dict)
    details: Optional[BroadcastDetails] = None
    
    @classmethod
    def from_dict(cls, data: dict) -> 'Broadcast':
        if not data:
            return None
        
        links = [Link.from_dict(link) for link in data.get('links', [])]
        embeds = data.get('embeds', {})
        
        # Extract details from embeds if available
        details = None
        if 'details' in embeds:
            details = BroadcastDetails.from_dict(embeds['details'])
        
        return cls(
            broadcast_title=data.get('broadcast_title', ''),
            start_timestamp=data.get('start_timestamp', ''),
            end_timestamp=data.get('end_timestamp', ''),
            links=links,
            embeds=embeds,
            details=details
        )
    
    def get_start_datetime(self) -> Optional[datetime]:
        """Parse and return start timestamp as datetime object."""
        try:
            return datetime.fromisoformat(self.start_timestamp.replace('Z', '+00:00'))
        except (ValueError, AttributeError):
            return None
    
    def get_end_datetime(self) -> Optional[datetime]:
        """Parse and return end timestamp as datetime object."""
        try:
            return datetime.fromisoformat(self.end_timestamp.replace('Z', '+00:00'))
        except (ValueError, AttributeError):
            return None


@dataclass
class Channel:
    """Represents a single live streaming channel."""
    channel_name: str
    now: Optional[Broadcast] = None
    next: Optional[Broadcast] = None
    next2: Optional[Broadcast] = None
    next3: Optional[Broadcast] = None
    next4: Optional[Broadcast] = None
    next5: Optional[Broadcast] = None
    
    @classmethod
    def from_dict(cls, data: dict) -> 'Channel':
        now = Broadcast.from_dict(data.get('now')) if data.get('now') else None
        next_broadcast = Broadcast.from_dict(data.get('next')) if data.get('next') else None
        
        # Handle additional next broadcasts
        next2 = Broadcast.from_dict(data.get('next2')) if data.get('next2') else None
        next3 = Broadcast.from_dict(data.get('next3')) if data.get('next3') else None
        next4 = Broadcast.from_dict(data.get('next4')) if data.get('next4') else None
        next5 = Broadcast.from_dict(data.get('next5')) if data.get('next5') else None
        
        return cls(
            channel_name=data.get('channel_name', ''),
            now=now,
            next=next_broadcast,
            next2=next2,
            next3=next3,
            next4=next4,
            next5=next5
        )
    
    def get_all_upcoming(self) -> List[Broadcast]:
        """Get all upcoming broadcasts in order."""
        upcoming = []
        for broadcast in [self.next, self.next2, self.next3, self.next4, self.next5]:
            if broadcast:
                upcoming.append(broadcast)
        return upcoming


@dataclass
class LiveBroadcastsResponse:
    """Response from the /live endpoint."""
    results: List[Channel] = field(default_factory=list)
    links: List[Link] = field(default_factory=list)
    
    @classmethod
    def from_dict(cls, data: dict) -> 'LiveBroadcastsResponse':
        results = [Channel.from_dict(channel) for channel in data.get('results', [])]
        links = [Link.from_dict(link) for link in data.get('links', [])]
        return cls(results=results, links=links)
    
    def get_channel(self, channel_name: str) -> Optional[Channel]:
        """Get a specific channel by name (e.g., '1' or '2')."""
        for channel in self.results:
            if channel.channel_name == channel_name:
                return channel
        return None


@dataclass
class Mixtape:
    """Represents a single continuous audio stream."""
    mixtape_alias: str
    title: str
    subtitle: Optional[str] = None
    description: Optional[str] = None
    description_html: Optional[str] = None
    audio_stream_endpoint: Optional[str] = None
    media: Optional[Media] = None
    now_playing_topic: Optional[str] = None
    credits: List[Dict[str, str]] = field(default_factory=list)
    links: List[Link] = field(default_factory=list)
    
    @classmethod
    def from_dict(cls, data: dict) -> 'Mixtape':
        media_data = data.get('media')
        links = [Link.from_dict(link) for link in data.get('links', [])]
        
        return cls(
            mixtape_alias=data.get('mixtape_alias', ''),
            title=data.get('title', ''),
            subtitle=data.get('subtitle'),
            description=data.get('description'),
            description_html=data.get('description_html'),
            audio_stream_endpoint=data.get('audio_stream_endpoint'),
            media=Media.from_dict(media_data) if media_data else None,
            now_playing_topic=data.get('now_playing_topic'),
            credits=data.get('credits', []),
            links=links
        )


@dataclass
class MixtapesResponse:
    """Response from the /mixtapes endpoint."""
    metadata: Dict[str, Any] = field(default_factory=dict)
    results: List[Mixtape] = field(default_factory=list)
    links: List[Link] = field(default_factory=list)
    
    @classmethod
    def from_dict(cls, data: dict) -> 'MixtapesResponse':
        results = [Mixtape.from_dict(mixtape) for mixtape in data.get('results', [])]
        links = [Link.from_dict(link) for link in data.get('links', [])]
        return cls(
            metadata=data.get('metadata', {}),
            results=results,
            links=links
        )
    
    def get_mixtape(self, alias: str) -> Optional[Mixtape]:
        """Get a specific mixtape by its alias (e.g., 'poolside')."""
        for mixtape in self.results:
            if mixtape.mixtape_alias == alias:
                return mixtape
        return None
