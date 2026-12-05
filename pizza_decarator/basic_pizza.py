from pizza import pizza
class BasicPizza(pizza):
    def get_description(self):
        return "Basic Pizza"

    def get_cost(self):
        return 50.00