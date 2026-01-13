import scrapetube

def get_channel_videos(channel_url):
    videos = scrapetube.get_channel(channel_url)
    return {video["videoId"] for video in videos}


def get_playlist_videos(playlist_id):
    videos = scrapetube.get_playlist(playlist_id)
    return {video["videoId"] for video in videos}


def find_missing(channel_url, playlist_id):
    channel_videos = get_channel_videos(channel_url)
    playlist_videos = get_playlist_videos(playlist_id)

    missing = channel_videos - playlist_videos
    return missing




channel_url = input("Paste channel URL: ")
playlist_id = input("Paste playlist ID: ")

missing_videos = find_missing(channel_url, playlist_id)

print("\nVideos missing from your playlist:\n")

if not missing_videos:
    print("Your playlist is fully up to date 🎉")
else:
    for vid in missing_videos:
        print(f"https://www.youtube.com/watch?v={vid}")

