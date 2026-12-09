from pricing_strategy import PricingStrategy

class CarPricing(PricingStrategy):

    def calculate_price(self, distance):
        base_fare = 15
        per_km_rate = 6
        return base_fare + (per_km_rate * distance)