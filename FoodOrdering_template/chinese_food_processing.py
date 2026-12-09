from order_processing import OrderProcessing

class ChineseFoodProcessing(OrderProcessing):
    def should_add_sauces(self):
        return True

    def add_sauces(self):
        print("chinese food requires sauces, adding them")

    def prepare_order(self):
        print("preparing chinese food")

    def pack_order(self):
        print("Packing chinese food and adding spoon and fork")
