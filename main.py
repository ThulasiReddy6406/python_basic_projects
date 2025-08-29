# main.py
from menu import Menu
from resources import ResourceManager
from coffee_machine import CoffeeMachine

menu = Menu()
resources = ResourceManager()
machine = CoffeeMachine()

while True:
    options = menu.get_items()
    choice = input(f"\nWhat would you like? ({options}): ").lower()

    if choice == "off":
        print("Turning off the machine. Goodbye!")
        break
    elif choice == "report":
        resources.report()
        machine.report()
    else:
        drink = menu.find_drink(choice)
        if drink:
            if resources.is_enough(drink):
                if machine.process_payment(drink.cost):
                    resources.use_resources(drink)
                    print(f"Here is your {drink.name} ☕. Enjoy!")
        else:
            print("Invalid option.")
