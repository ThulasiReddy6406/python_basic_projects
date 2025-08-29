# resource.py
class ResourceManager:
    def __init__(self):
        self.resources = {
            "water": 1000,
            "milk": 800,
            "coffee": 500
        }

    def report(self):
        print("\nResource Report:")
        for item, amount in self.resources.items():
            print(f"{item.capitalize()}: {amount}ml")

    def is_enough(self, drink):
        for item in self.resources:
            if getattr(drink, item) > self.resources[item]:
                print(f"Sorry, not enough {item}!")
                return False
        return True

    def use_resources(self, drink):
        self.resources["water"] -= drink.water
        self.resources["milk"] -= drink.milk
        self.resources["coffee"] -= drink.coffee
