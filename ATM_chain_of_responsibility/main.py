from hundred_dollar_handler import HundredDollarHandler
from fifty_dollar_handler import FiftyDollarHandler
from ten_dollar_handler import TenDollarHandler
# from cash_handler import CashHandler
from cash_request import CashRequest

def main():
    hundred_dollar = HundredDollarHandler()
    fifty_dollar = FiftyDollarHandler()
    ten_dollar = TenDollarHandler()

    # handler = CashHandler()

    hundred_dollar.set_next(fifty_dollar).set_next(ten_dollar)

    print("\nWithdraw 350:")
    request = CashRequest(350)
    hundred_dollar.dispense(request)

    print("\nWithdraw 340:")
    request = CashRequest(340) 
    hundred_dollar.dispense(request)

    print("\nWithdraw 325:")
    request = CashRequest(325) 
    hundred_dollar.dispense(request)

if __name__=="__main__":
    main()


