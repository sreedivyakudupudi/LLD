
from MediaPlayer import MediaPlayer
class VLCAdapter(MediaPlayer):
    def __init__(self, vlc_player):
        self.vlc_player = vlc_player

    def play(self, filename):
        self.vlc_player.play(filename)

    def pause(self):
        self.vlc_player.pause()

    def stop(self):
        self.vlc_player.stop()