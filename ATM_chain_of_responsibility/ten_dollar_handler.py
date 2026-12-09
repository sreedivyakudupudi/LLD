from cash_handler import CashHandler
class TenDollarHandler(CashHandler):
    def __init__(self):
        super().__init__(10)
