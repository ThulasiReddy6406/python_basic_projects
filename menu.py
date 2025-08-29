# menu.py
from coffe_making import CoffeeDrink

class Menu:
    def __init__(self):
        self.menu = [
            CoffeeDrink("espresso", water=50, milk=0, coffee=18, cost=30),       # ₹30
            CoffeeDrink("latte", water=200, milk=150, coffee=24, cost=50),       # ₹50
            CoffeeDrink("cappuccino", water=250, milk=100, coffee=24, cost=60)   # ₹60
        ]

    def get_items(self):
        return ", ".join([drink.name for drink in self.menu])

    def find_drink(self, name):
        for drink in self.menu:
            if drink.name == name:
                return drink
        return None
