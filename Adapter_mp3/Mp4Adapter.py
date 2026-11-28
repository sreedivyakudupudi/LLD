from MediaPlayer import MediaPlayer
class Mp4Adapter(MediaPlayer):
    def __init__(self, mp4_player):
        self.mp4_player = mp4_player

    def play(self, filename):
        self.mp4_player.play(filename)

    def pause(self):
        self.mp4_player.pause()

    def stop(self):
        self.mp4_player.stop()