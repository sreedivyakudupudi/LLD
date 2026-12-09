class Groceries:
    def __init__(self, product, price, expiry_date):
        self.product = product
        self.expiry_date = expiry_date
        self.price = price

    def accept(self, visitor):
        return visitor.visit_groceries(self)