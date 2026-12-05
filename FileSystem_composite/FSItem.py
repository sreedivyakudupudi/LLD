from abc import ABC, abstractmethod

class FSItem(ABC):
    @abstractmethod
    def get_size(self):
        pass

    @abstractmethod
    def display_structure(self):
        pass

    @abstractmethod
    def delete(self):
        pass

