from order_processing import OrderProcessing

class BiriyaniProcessing(OrderProcessing):
    def prepare_order(self):
        print("Preparing Biriyani")

    def pack_order(self):
        print("Biriyani parcel packed")
