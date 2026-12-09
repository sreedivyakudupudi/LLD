class RideBooking:
    def __init__(self, pricing_strategy):
        self.pricing_strategy = pricing_strategy

    def calculate_fare(self, distance):
        return self.pricing_strategy.calculate_price(distance)