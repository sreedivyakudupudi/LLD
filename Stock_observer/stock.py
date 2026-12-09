class Stock:
    def __init__(self, name, price):
        self.name = name
        self.price = price
        self.observers = []

    def notify_observers(self):
        for observer in self.observers:
            observer.update(self, self.price)

    def update_price(self, new_price):
        self.price = new_price
        self.notify_observers()

    def add_observer(self, observer):
        if observer in self.observers:
            print(f"{observer.name} is already observing {self.name}.")
        else:
            self.observers.append(observer)

    def remove_observer(self, observer):
        if observer in self.observers:
            self.observers.remove(observer)
        else:
            print(f"{observer.name} is not observing {self.name}.")
