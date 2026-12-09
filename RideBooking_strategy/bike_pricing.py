from pricing_strategy import PricingStrategy

class BikePricing(PricingStrategy):

    def calculate_price(self, distance):
        base_fare = 5
        per_km_rate = 2
        return base_fare + (per_km_rate * distance)