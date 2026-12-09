from abc import ABC, abstractmethod
class Mediator(ABC):
    @abstractmethod
    def request_landing():
        pass

    @abstractmethod
    def request_takeoff():
        pass

    
    