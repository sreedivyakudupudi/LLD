import MediaPlayer

class AudioPlayer():
    def __init__(self, player: MediaPlayer):
        self.player = player

    def play(self, filename):
        self.player.play(filename)

    def pause(self):
        self.player.pause()

    def stop(self):
        self.player.stop()
    
