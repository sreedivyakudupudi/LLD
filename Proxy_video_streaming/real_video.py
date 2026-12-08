from video import Video

class RealVideo(Video):
    def __init__(self, filename):
        self.filename = filename
        self.load_video_from_disk()

    def load_video_from_disk(self):
        print(f"Loading video from disk: {self.filename}")

    def playback(self):
        print(f"Playing video: {self.filename}")