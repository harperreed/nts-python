"""
Example: Display current live broadcasts across all NTS channels
"""

from nts import NTSClient
from datetime import datetime


def main():
    # Create client
    client = NTSClient()

    try:
        # Get live broadcasts
        print("Fetching live broadcasts from NTS Radio...\n")
        live = client.get_live_broadcasts()

        # Display each channel
        for channel in live.results:
            print("=" * 70)
            print(f"NTS CHANNEL {channel.channel_name}")
            print("=" * 70)

            # Current show
            if channel.now:
                show = channel.now
                print(f"\n🔴 NOW PLAYING")
                print(f"   {show.broadcast_title}")

                # Show time info
                start = show.get_start_datetime()
                end = show.get_end_datetime()
                if start and end:
                    now = datetime.now(start.tzinfo)
                    elapsed = now - start
                    remaining = end - now
                    print(f"   Started: {elapsed.seconds // 60} minutes ago")
                    print(f"   Ends in: {remaining.seconds // 60} minutes")

                # Show details
                if show.details:
                    if show.details.description:
                        desc = show.details.description
                        if len(desc) > 200:
                            desc = desc[:200] + "..."
                        print(f"   {desc}")

                    if show.details.location_long:
                        print(f"   📍 {show.details.location_long}")

                    if show.details.mixcloud:
                        print(f"   🎵 Mixcloud: {show.details.mixcloud}")

            # Upcoming shows
            upcoming = channel.get_all_upcoming()
            if upcoming:
                print(f"\n📅 UPCOMING")
                for idx, show in enumerate(upcoming[:3], 1):  # Show next 3
                    start = show.get_start_datetime()
                    if start:
                        time_str = start.strftime("%H:%M")
                        print(f"   {idx}. {time_str} - {show.broadcast_title}")
                    else:
                        print(f"   {idx}. {show.broadcast_title}")

            print("\n")

    except Exception as e:
        print(f"Error: {e}")

    finally:
        client.close()


if __name__ == "__main__":
    main()
