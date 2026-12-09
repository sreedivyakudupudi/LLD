from visitor import Visitor

class InvoiceVisitor(Visitor):
    def visit_groceries(self, grocery):
        print("Invoice: Price:", grocery.price, "Expiry date: ", grocery.expiry_date)

    def visit_electronics(self, gadget):
        print("Invoice: Price:", gadget.price, "Warranty: ", gadget.warranty)

    def visit_clothes(self, cloth):
        print("Invoice: Price:", cloth.price, "Size: ", cloth.size)

