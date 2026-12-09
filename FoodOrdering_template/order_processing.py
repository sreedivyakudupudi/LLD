from abc import ABC, abstractmethod
class OrderProcessing(ABC):
    def _run_template(self):
        self.receive_order()
        self.validate_order()
        
        if self.should_add_sauces():
            self.add_sauces()
        
        self.prepare_order()
        self.pack_order()
        self.deliver_order()
        
    def receive_order(self):
        print("Order received")

    def validate_order(self):
        print("validating order")

    @abstractmethod
    def prepare_order(self):
        pass

    @abstractmethod
    def pack_order(self):
        pass

    def deliver_order(self):
        print("delivering order")

    def should_add_sauces(self):
        return False

    def add_sauces(self):
        print("Adding Sauces")