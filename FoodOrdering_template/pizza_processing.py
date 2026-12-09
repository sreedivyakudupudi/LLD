from order_processing import OrderProcessing

class PizzaProcessing(OrderProcessing):

    def prepare_order(self):
        print("preparing pizza")

    def pack_order(self):
        print("Pizza packed in pizza box. Ready to deliver")
        

