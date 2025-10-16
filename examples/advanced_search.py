"""
Example: Advanced - Display schedule and search for shows
"""

from nts import NTSClient
from datetime import datetime, timedelta


def display_todays_schedule(client):
    """Display today's complete schedule across all channels."""
    print("\n" + "=" * 70)
    print("TODAY'S SCHEDULE")
    print("=" * 70 + "\n")

    live = client.get_live_broadcasts()

    for channel in live.results:
        print(f"CHANNEL {channel.channel_name}")
        print("-" * 70)

        # Collect all broadcasts
        all_shows = []
        if channel.now:
            all_shows.append(("NOW", channel.now))

        for show in channel.get_all_upcoming():
            all_shows.append(("UPCOMING", show))

        # Display with times
        for status, show in all_shows:
            start = show.get_start_datetime()
            end = show.get_end_datetime()

            if start:
                time_str = start.strftime("%H:%M")
                marker = "🔴" if status == "NOW" else "  "
                print(f"{marker} {time_str} - {show.broadcast_title}")

                if show.details and show.details.location_short:
                    print(f"      [{show.details.location_short}]")

        print()


def search_shows_by_keyword(client, keyword):
    """Search for shows containing a keyword in their title or description."""
    print(f"\n🔍 Searching for shows matching '{keyword}'...\n")

    live = client.get_live_broadcasts()
    matches = []

    for channel in live.results:
        for show in [channel.now] + channel.get_all_upcoming():
            if not show:
                continue

            # Search in title
            if keyword.lower() in show.broadcast_title.lower():
                matches.append((channel.channel_name, show, "title"))
                continue

            # Search in description
            if show.details and show.details.description:
                if keyword.lower() in show.details.description.lower():
                    matches.append((channel.channel_name, show, "description"))

    if matches:
        print(f"Found {len(matches)} matches:")
        print()
        for channel_name, show, match_type in matches:
            start = show.get_start_datetime()
            time_str = start.strftime("%H:%M") if start else "Unknown"
            print(f"Channel {channel_name} @ {time_str}")
            print(f"  {show.broadcast_title}")
            if match_type == "description" and show.details:
                # Show snippet
                desc = show.details.description
                idx = desc.lower().find(keyword.lower())
                snippet_start = max(0, idx - 50)
                snippet_end = min(len(desc), idx + len(keyword) + 50)
                snippet = desc[snippet_start:snippet_end]
                print(f"  ...{snippet}...")
            print()
    else:
        print(f"No shows found matching '{keyword}'")


def find_shows_from_location(client, location):
    """Find all shows from a specific location."""
    print(f"\n📍 Finding shows from {location}...\n")

    live = client.get_live_broadcasts()
    matches = []

    for channel in live.results:
        for show in [channel.now] + channel.get_all_upcoming():
            if not show or not show.details:
                continue

            if show.details.location_long and location.lower() in show.details.location_long.lower():
                matches.append((channel.channel_name, show))
            elif show.details.location_short and location.lower() in show.details.location_short.lower():
                matches.append((channel.channel_name, show))

    if matches:
        print(f"Found {len(matches)} shows from {location}:")
        print()
        for channel_name, show in matches:
            print(f"Channel {channel_name}: {show.broadcast_title}")
            if show.details:
                print(f"  Location: {show.details.location_long or show.details.location_short}")
            print()
    else:
        print(f"No shows found from {location}")


def main():
    with NTSClient() as client:
        # Display today's schedule
        display_todays_schedule(client)

        # Search examples
        search_shows_by_keyword(client, "music")

        # Find shows from specific location
        find_shows_from_location(client, "London")

        # Display mixtapes summary
        print("\n" + "=" * 70)
        print("INFINITE MIXTAPES")
        print("=" * 70 + "\n")

        mixtapes = client.get_mixtapes()
        for mixtape in mixtapes.results:
            print(f"🎵 {mixtape.title}")
            if mixtape.subtitle:
                print(f"   {mixtape.subtitle}")

        print(f"\n💿 {len(mixtapes.results)} mixtapes available for continuous streaming")


if __name__ == "__main__":
    main()
