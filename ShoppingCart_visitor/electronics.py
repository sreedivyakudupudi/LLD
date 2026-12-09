class Electronics:
    def __init__(self, price, warranty):
        self.price = price
        self.warranty = warranty

    def accept(self, visitor):
        return visitor.visit_electronics(self)
        