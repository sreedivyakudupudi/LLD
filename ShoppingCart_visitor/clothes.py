class Clothes:
    def __init__(self, price, size):
        self.price = price
        self.size = size

    def accept(self, visitor):
        return visitor.visit_clothes(self)