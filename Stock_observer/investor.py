from abc import ABC, abstractmethod
class Investor(ABC):
    def __init__(self, name):
        self.name = name
        self.list_of_stocks = []

    @abstractmethod
    def send_notification(self, stock, new_price):
        pass
    
    def update(self, stock, new_price):
        self.send_notification(stock, new_price)

    
    def add_stock(self, stock):
        if stock not in self.list_of_stocks:
            self.list_of_stocks.append(stock)
            stock.add_observer(self)
        else:
            print(f"{self.name} is already observing {stock.name}.")

    
    def remove_stock(self, stock):
        if stock in self.list_of_stocks:
            self.list_of_stocks.remove(stock)
            stock.remove_observer(self)
        else:
            print(f"{self.name} is not observing {stock.name}.")

    
    def list_stocks(self):
        if self.list_of_stocks:
            print(f"\n{self.name} is observing the following stocks:")
            for stock in self.list_of_stocks:
                print(f"- {stock.name}: ${stock.price}")
        else:
            print(f"{self.name} is not observing any stocks.")