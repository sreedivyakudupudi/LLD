from investor import Investor

class MobileInvestor(Investor):
    def __init__(self, name):
        super().__init__(name)

    def send_notification(self, stock, new_price):
        print("\nHi Alias!!\nThe price of stock {} has changed to ${}.".format(stock.name, new_price),"\n check your mobile app for more details.")


    
        