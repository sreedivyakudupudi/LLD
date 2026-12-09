from abc import ABC, abstractmethod

class PricingStrategy(ABC):
    @abstractmethod
    def calculate_price(self):
        pass

    def set_strategy(self, strategy):
        self.strategy = strategy