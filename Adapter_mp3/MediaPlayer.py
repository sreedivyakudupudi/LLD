from abc import ABC, abstractmethod
class MediaPlayer(ABC):
    def __init__(self, media_file):
        self.media_file = media_file
        self.is_playing = False

    @abstractmethod
    def play(self):
        pass

    @abstractmethod
    def pause(self):
        pass

    @abstractmethod
    def stop(self):
        pass