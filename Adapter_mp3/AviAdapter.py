from MediaPlayer import MediaPlayer

class AviAdapter(MediaPlayer):
    def __init__(self, avi_player):
        self.avi_player = avi_player

    def play(self, filename):
        self.avi_player.play_avi(filename)

    def pause(self):
        self.avi_player.pause_avi()

    def stop(self):
        self.avi_player.stop_avi()