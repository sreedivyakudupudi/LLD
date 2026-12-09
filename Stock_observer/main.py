from web_investor import WebInvestor
from mobile_investor import MobileInvestor
from stock import Stock

def main():
    # Create a stock
    stock = Stock("AAPL", 150.0)
    factset_stock = Stock("FACTSET", 200.0)

    # Create investors
    mobile_investor = MobileInvestor("Alice")
    web_investor = WebInvestor("Bob")

    # Investors add stocks to observe
    mobile_investor.add_stock(stock)
    web_investor.add_stock(stock)
    mobile_investor.add_stock(factset_stock)

    # Update the stock price
    stock.update_price(130.0)

    print("\nListing stocks for each investor:")
    mobile_investor.list_stocks()
    web_investor.list_stocks()

if __name__ == "__main__":
    main()