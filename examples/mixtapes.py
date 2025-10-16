"""
Example: Browse and display NTS infinite mixtapes
"""

from nts import NTSClient


def main():
    # Create client
    client = NTSClient()

    try:
        # Get mixtapes
        print("Fetching NTS Infinite Mixtapes...\n")
        mixtapes_response = client.get_mixtapes()

        print("=" * 70)
        print("NTS INFINITE MIXTAPES")
        print("=" * 70)
        print()

        # Display each mixtape
        for idx, mixtape in enumerate(mixtapes_response.results, 1):
            print(f"{idx}. {mixtape.title}")

            if mixtape.subtitle:
                print(f"   {mixtape.subtitle}")

            if mixtape.description:
                desc = mixtape.description
                if len(desc) > 150:
                    desc = desc[:150] + "..."
                print(f"   {desc}")

            if mixtape.audio_stream_endpoint:
                print(f"   🎧 Stream: {mixtape.audio_stream_endpoint}")

            if mixtape.media and mixtape.media.picture_large:
                print(f"   🖼️  Artwork: {mixtape.media.picture_large}")

            if mixtape.credits:
                print(f"   👥 {len(mixtape.credits)} contributing shows")

            print()

        print("=" * 70)
        print(f"Total: {len(mixtapes_response.results)} mixtapes available")
        print("=" * 70)

        # Show metadata if available
        if mixtapes_response.metadata:
            print("\nCollection Info:")
            for key, value in mixtapes_response.metadata.items():
                print(f"  {key}: {value}")

    except Exception as e:
        print(f"Error: {e}")

    finally:
        client.close()


if __name__ == "__main__":
    main()
