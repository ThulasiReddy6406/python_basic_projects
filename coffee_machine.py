# machine.py
class CoffeeMachine:
    def __init__(self):
        self.money_collected = 0

    def process_payment(self, cost):
        print(f"Cost: ₹{cost}")
        try:
            amount_paid = float(input("Please enter amount in ₹: "))
        except ValueError:
            print("Invalid input. Please enter a number.")
            return False

        if amount_paid < cost:
            print("Sorry, not enough money. Money refunded.")
            return False
        else:
            change = round(amount_paid - cost, 2)
            if change > 0:
                print(f"Here is your ₹{change} change.")
            self.money_collected += cost
            return True

    def report(self):
        print(f"\nMoney Collected: ₹{self.money_collected}")
