from cash_handler import CashHandler
class HundredDollarHandler(CashHandler):
    def __init__(self):
        super().__init__(100)
