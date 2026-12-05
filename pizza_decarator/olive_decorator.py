from pizza_decorator import PizzaDecorator
class OliveDecorator(PizzaDecorator):
    def __init__(self, pizza):
        super().__init__(pizza)

    def get_description(self):
        return self._pizza.get_description() + ", Olives"

    def get_cost(self):
        return self._pizza.get_cost() + 25.00