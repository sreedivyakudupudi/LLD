from electronics import Electronics
from clothes import Clothes
from groceries import Groceries
from tax_visitor import TaxVisitor
from invoice_visitor import InvoiceVisitor

def main():
    Ac = Electronics(45000, 2)
    shirt = Clothes(250, "M")
    apple = Groceries("apple", 4, 30)

    taxvisitor = TaxVisitor()
    shirt.accept(taxvisitor)

    invoice = InvoiceVisitor()
    shirt.accept(invoice)

if __name__=="__main__":
    main()

