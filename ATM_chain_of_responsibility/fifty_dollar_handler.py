from cash_handler import CashHandler
class FiftyDollarHandler(CashHandler):
    def __init__(self):
        super().__init__(50)