# NTS Python Client

A comprehensive Python library for interacting with the NTS Radio API (v2). Access live broadcasts, show schedules, and infinite mixtapes programmatically.

## Features

- 🎵 Fetch current and upcoming live broadcasts
- 📻 Access all NTS channels
- 🎧 Get infinite mixtape streams
- 📊 Type-hinted for better IDE support
- 🔄 Automatic JSON parsing to Python objects
- 🛡️ Error handling and request timeouts

## Installation

### From PyPI (when published)

```bash
pip install nts-python
# or with uv
uv pip install nts-python
```

### From Source

```bash
git clone https://github.com/yourusername/nts-python.git
cd nts-python

# Using uv (recommended)
uv pip install -e .

# Or using pip
pip install -e .
```

## Quick Start

```python
from nts import NTSClient

# Create a client instance
client = NTSClient()

# Get live broadcasts
live = client.get_live_broadcasts()
for channel in live.results:
    if channel.now:
        print(f"Channel {channel.channel_name}: {channel.now.broadcast_title}")

# Get mixtapes
mixtapes = client.get_mixtapes()
for mixtape in mixtapes.results:
    print(f"{mixtape.title}: {mixtape.audio_stream_endpoint}")

# Always close the client when done
client.close()
```

Or run the quickstart example:

```bash
uv run python examples/quickstart.py
```

## Usage Examples

### Working with Live Broadcasts

```python
from nts import NTSClient

client = NTSClient()
live = client.get_live_broadcasts()

# Get specific channel
channel_1 = live.get_channel('1')
if channel_1 and channel_1.now:
    current = channel_1.now
    print(f"Now Playing: {current.broadcast_title}")
    print(f"Starts: {current.get_start_datetime()}")
    print(f"Ends: {current.get_end_datetime()}")
    
    # Access broadcast details
    if current.details:
        print(f"Description: {current.details.description}")
        print(f"Location: {current.details.location_long}")
        if current.details.media:
            print(f"Artwork: {current.details.media.picture_large}")

# Get upcoming shows
if channel_1:
    upcoming = channel_1.get_all_upcoming()
    print(f"\nUpcoming shows on Channel 1:")
    for show in upcoming:
        print(f"- {show.broadcast_title} at {show.start_timestamp}")
```

### Working with Mixtapes

```python
from nts import NTSClient

client = NTSClient()
mixtapes = client.get_mixtapes()

# List all mixtapes
for mixtape in mixtapes.results:
    print(f"{mixtape.title}")
    print(f"  {mixtape.subtitle}")
    print(f"  Stream: {mixtape.audio_stream_endpoint}")
    if mixtape.media:
        print(f"  Artwork: {mixtape.media.picture_large}")
    print()

# Get specific mixtape
poolside = mixtapes.get_mixtape('poolside')
if poolside:
    print(f"Found: {poolside.title}")
    print(f"Description: {poolside.description}")
    print(f"Credits: {len(poolside.credits)} contributors")
```

### Using Context Manager

```python
from nts import NTSClient

# Automatically closes the session
with NTSClient() as client:
    live = client.get_live_broadcasts()
    print(f"Found {len(live.results)} channels")
```

### Error Handling

```python
from nts import NTSClient
import requests

client = NTSClient(timeout=10)

try:
    live = client.get_live_broadcasts()
    # Process data...
except requests.exceptions.Timeout:
    print("Request timed out")
except requests.exceptions.HTTPError as e:
    print(f"HTTP error occurred: {e}")
except requests.exceptions.RequestException as e:
    print(f"Request failed: {e}")
finally:
    client.close()
```

## API Reference

### NTSClient

Main client for interacting with the NTS API.

**Methods:**
- `get_live_broadcasts()` → `LiveBroadcastsResponse`: Get current and upcoming shows
- `get_mixtapes()` → `MixtapesResponse`: Get infinite mixtape streams
- `close()`: Close the HTTP session

**Parameters:**
- `timeout` (int): Request timeout in seconds (default: 30)

### LiveBroadcastsResponse

Response containing live channel information.

**Attributes:**
- `results` (List[Channel]): List of active channels
- `links` (List[Link]): API links

**Methods:**
- `get_channel(channel_name: str)` → `Optional[Channel]`: Get channel by name

### Channel

Represents a single live streaming channel.

**Attributes:**
- `channel_name` (str): Channel identifier (e.g., "1", "2")
- `now` (Optional[Broadcast]): Currently playing show
- `next` (Optional[Broadcast]): Next scheduled show
- `next2...next5` (Optional[Broadcast]): Additional upcoming shows

**Methods:**
- `get_all_upcoming()` → `List[Broadcast]`: Get all upcoming broadcasts

### Broadcast

Represents a scheduled program.

**Attributes:**
- `broadcast_title` (str): Show title
- `start_timestamp` (str): ISO 8601 start time
- `end_timestamp` (str): ISO 8601 end time
- `details` (Optional[BroadcastDetails]): Rich metadata
- `links` (List[Link]): API links

**Methods:**
- `get_start_datetime()` → `Optional[datetime]`: Parse start time
- `get_end_datetime()` → `Optional[datetime]`: Parse end time

### BroadcastDetails

Rich metadata about a show.

**Attributes:**
- `name` (str): Full program name
- `description` (str): Plain text description
- `description_html` (str): HTML description
- `location_short` (str): Short location (e.g., "LDN")
- `location_long` (str): Full location (e.g., "London")
- `media` (Optional[Media]): Artwork URLs
- `external_links` (List[str]): Social/external links
- `mixcloud` (Optional[str]): Mixcloud recording URL
- `show_alias` (str): Show slug
- `episode_alias` (str): Episode slug

### MixtapesResponse

Response containing mixtape information.

**Attributes:**
- `metadata` (dict): Collection metadata
- `results` (List[Mixtape]): Available mixtapes
- `links` (List[Link]): API links

**Methods:**
- `get_mixtape(alias: str)` → `Optional[Mixtape]`: Get mixtape by alias

### Mixtape

Represents a continuous audio stream.

**Attributes:**
- `mixtape_alias` (str): URL slug/identifier
- `title` (str): Mixtape name
- `subtitle` (str): Tagline
- `description` (str): Plain text description
- `audio_stream_endpoint` (str): Direct streaming URL
- `media` (Optional[Media]): Artwork URLs
- `credits` (List[dict]): Contributors

### Media

Image URLs at various resolutions.

**Attributes:**
- `picture_large` (str): Large square image
- `picture_medium` (str): Medium square image
- `picture_small` (str): Small square image
- `picture_thumb` (str): Thumbnail
- `background_large` (str): Large background image
- And more...

## Advanced Usage

### Building a Now Playing Display

```python
from nts import NTSClient
from datetime import datetime

def display_now_playing():
    client = NTSClient()
    live = client.get_live_broadcasts()
    
    for channel in live.results:
        if channel.now:
            now = channel.now
            print(f"\n{'='*60}")
            print(f"NTS CHANNEL {channel.channel_name}")
            print(f"{'='*60}")
            print(f"Now Playing: {now.broadcast_title}")
            
            if now.details:
                print(f"Description: {now.details.description}")
                if now.details.location_long:
                    print(f"Location: {now.details.location_long}")
            
            # Show time remaining
            end_time = now.get_end_datetime()
            if end_time:
                remaining = end_time - datetime.now(end_time.tzinfo)
                print(f"Time Remaining: {remaining.seconds // 60} minutes")
            
            # Show upcoming
            if channel.next:
                print(f"\nUp Next: {channel.next.broadcast_title}")

display_now_playing()
```

### Creating a Mixtape Player

```python
from nts import NTSClient

def list_mixtapes_for_mood(mood_keyword):
    """Find mixtapes matching a mood."""
    client = NTSClient()
    mixtapes = client.get_mixtapes()
    
    matches = []
    for mixtape in mixtapes.results:
        description = (mixtape.description or '').lower()
        if mood_keyword.lower() in description:
            matches.append({
                'title': mixtape.title,
                'subtitle': mixtape.subtitle,
                'stream_url': mixtape.audio_stream_endpoint
            })
    
    return matches

# Find relaxing music
relaxing_mixes = list_mixtapes_for_mood('chill')
for mix in relaxing_mixes:
    print(f"{mix['title']}: {mix['stream_url']}")
```

## Examples

Check out the `examples/` directory for complete working examples:

- **quickstart.py** - Basic usage to get started quickly
- **live_broadcasts.py** - Display current shows and schedules
- **mixtapes.py** - Browse all infinite mixtapes
- **advanced_search.py** - Search and filter shows by keyword or location

Run any example:

```bash
uv run python examples/quickstart.py
uv run python examples/live_broadcasts.py
```

## Development

```bash
# Clone the repository
git clone https://github.com/yourusername/nts-python.git
cd nts-python

# Install with development dependencies (using uv)
uv pip install -e ".[dev]"

# Or with pip
pip install -e ".[dev]"

# Run tests
uv run pytest

# Format code
uv run black nts/

# Type checking
uv run mypy nts/

# Lint with ruff
uv run ruff check nts/
```

## Requirements

- Python 3.10+
- requests >= 2.32.5

## License

MIT License - see LICENSE file for details.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## Acknowledgments

- Built for the [NTS Radio](https://www.nts.live/) API
- Not officially affiliated with NTS Radio

## Links

- [NTS Radio Website](https://www.nts.live/)
- [API Documentation](https://www.nts.live/api/v2/)
- [GitHub Repository](https://github.com/yourusername/nts-python)

## Project Structure

```
nts-python/
├── nts/                    # Main package
│   ├── __init__.py        # Package exports
│   ├── nts_client.py      # NTSClient class
│   ├── models.py          # Data models
│   └── exceptions.py      # Custom exceptions
├── examples/               # Working examples
│   ├── quickstart.py
│   ├── live_broadcasts.py
│   ├── mixtapes.py
│   └── advanced_search.py
├── pyproject.toml         # Package configuration
└── README.md
```

## Changelog

### 0.1.0 (2025)
- Initial release
- Support for live broadcasts endpoint
- Support for mixtapes endpoint
- Full type hinting
- Comprehensive documentation
- Working examples included
