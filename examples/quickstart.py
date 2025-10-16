"""
Quick Start Example - Get up and running in seconds
"""

from nts import NTSClient


def main():
    print("🎵 NTS Radio API Quick Start\n")

    # Create a client
    client = NTSClient()

    # Get what's playing now
    print("=" * 60)
    print("CURRENTLY PLAYING")
    print("=" * 60 + "\n")

    live = client.get_live_broadcasts()
    for channel in live.results:
        if channel.now:
            print(f"📻 Channel {channel.channel_name}")
            print(f"   {channel.now.broadcast_title}")
            if channel.now.details and channel.now.details.location_long:
                print(f"   📍 {channel.now.details.location_long}")
            print()

    # Get a mixtape
    print("=" * 60)
    print("FEATURED MIXTAPE")
    print("=" * 60 + "\n")

    mixtapes = client.get_mixtapes()
    if mixtapes.results:
        featured = mixtapes.results[0]
        print(f"🎧 {featured.title}")
        if featured.subtitle:
            print(f"   {featured.subtitle}")
        if featured.audio_stream_endpoint:
            print(f"   Stream: {featured.audio_stream_endpoint}")

    print("\n✨ That's it! Check out the examples/ folder for more.")

    client.close()


if __name__ == "__main__":
    main()
