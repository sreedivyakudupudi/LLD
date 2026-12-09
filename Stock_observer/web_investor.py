from investor import Investor

class WebInvestor(Investor):
    def __init__(self, name):
        super().__init__(name)

    def send_notification(self, stock, new_price):
        print("\nHi {}!!\nThe price of stock {} has changed to ${}.".format(self.name, stock.name, new_price),"\n check your web dashboard for more details.")