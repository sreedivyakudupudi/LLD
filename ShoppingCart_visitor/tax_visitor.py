from visitor import Visitor

class TaxVisitor(Visitor):
    def visit_electronics(self, gadget):
        tax = gadget.price *0.2
        print("Tax for Electronics is:", tax)

    def visit_clothes(self, cloth):
        tax = cloth.price *0.1
        print("Tax for Groceries is:", tax)

    def visit_groceries(self, grocery):
        tax = grocery.price * 0.1
        print("Tax for clothes is: ", tax)