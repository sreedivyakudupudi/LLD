class CashRequest:
    def __init__(self, amount):
        if(amount<=0):
            raise ValueError("Amount must be positive")
        
        self.amount = amount

    