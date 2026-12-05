from pizza_decorator import PizzaDecorator

class VeggiesDecorator(PizzaDecorator):
    def __init__(self, pizza):
        super().__init__(pizza)

    def get_description(self):
        return self._pizza.get_description() + ", Veggies"

    def get_cost(self):
        return self._pizza.get_cost() + 15.00