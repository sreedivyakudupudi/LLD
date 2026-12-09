from pricing_strategy import PricingStrategy

class AutoPricing(PricingStrategy):

    def calculate_price(self, distance):
        base_fare = 10
        per_km_rate = 4
        return base_fare + (per_km_rate * distance)