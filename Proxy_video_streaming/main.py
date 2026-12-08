from proxy_video import ProxyVideo
def main():
    video = ProxyVideo("example_video.mp4", user_role="free")
    video.playback()

    print("\nPlaying the video again:")
    video.playback()

    premium_video = ProxyVideo("premium_video.mp4", user_role="premium")
    premium_video.playback()

if __name__ == "__main__":
    main()

    