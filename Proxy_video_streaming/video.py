from abc import ABC, abstractmethod
class Video(ABC):
    @abstractmethod
    def playback(self):
        pass