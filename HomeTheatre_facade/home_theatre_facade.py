from amplifier import Amplifier
from dvd_player import DVDPlayer
from projector import Projector
from lights import Lights
from screen import Screen
from streaming import Streaming

class HomeTheatreFacade:
    def __init__(self):
        self.amplifier = Amplifier()
        self.dvd_player = DVDPlayer()
        self.projector = Projector()
        self.lights = Lights()
        self.screen = Screen()
        self.streaming = Streaming()

    def watch_movie(self, movie):
        print("Get ready to watch a movie...")
        self.lights.dim(10)
        self.screen.down()
        self.projector.on()
        self.projector.wide_screen_mode()
        self.amplifier.on()
        self.amplifier.set_volume(5)
        self.dvd_player.on()
        self.dvd_player.play(movie)
        self.streaming.on()
        print("\n\n")

    def end_movie(self):
        print("Shutting down the home theatre...")
        self.lights.on()
        self.screen.up()
        self.projector.off()
        self.amplifier.off()
        self.dvd_player.stop()
        self.dvd_player.eject()
        self.dvd_player.off()
        self.streaming.off()
        print("\n\n")

if __name__ == "__main__":
    home_theatre = HomeTheatreFacade()
    home_theatre.watch_movie("Inception")
    home_theatre.end_movie()