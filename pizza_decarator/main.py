from basic_pizza import BasicPizza
from olive_decorator import OliveDecorator
from veggies_decorator import VeggiesDecorator
from cheese_decorator import CheeseDecorator


def main():

    pizza = BasicPizza()

    print("Description:", pizza.get_description())
    print("Cost:", pizza.get_cost())

    print("\nAdding Olives...")
    pizza = OliveDecorator(pizza)

    print("Description:", pizza.get_description())
    print("Cost:", pizza.get_cost())

    print("\nAdding Veggies...")
    pizza = VeggiesDecorator(pizza)

    print("Description:", pizza.get_description())
    print("Cost:", pizza.get_cost())

    print("\nAdding Cheese...")
    pizza = CheeseDecorator(pizza)

    print("Description:", pizza.get_description())
    print("Cost:", pizza.get_cost())


if __name__ == "__main__":
    main()