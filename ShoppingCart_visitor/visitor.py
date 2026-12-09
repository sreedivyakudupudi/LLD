from abc import ABC, abstractmethod

class Visitor(ABC):
    @abstractmethod
    def visit_electronics(self, gadget):
        pass

    @abstractmethod
    def visit_groceries(self, grocery):
        pass

    @abstractmethod
    def visit_clothes(self, cloth):
        pass

