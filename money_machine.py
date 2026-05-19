class MoneyMachine:

    CURRENCY = "€"

    COIN_VALUES = {
        "10 cent": 0.10,
        "20 cent": 0.20,
        "50 cent": 0.5,
        "1 euro": 1.0,
        "2 euro": 2.0
    }

    def __init__(self):
        self.profit = 0
        self.money_received = 0

    def report(self):
        """Prints the current profit"""
        print(f"Money: {self.CURRENCY}{self.profit}")

    def process_coins(self):
        """Returns the total calculated from coins inserted."""
        print("Please insert coins.")
        for coin in self.COIN_VALUES:
            self.money_received += int(input(f"How many {coin}?: ")) * self.COIN_VALUES[coin]
            print(f"You have inserted {self.CURRENCY}{self.money_received}")
        return self.money_received

    def make_payment(self, cost):
        """Returns True when payment is accepted, or False if insufficient."""
        print(f"Your drink costs {self.CURRENCY}{cost}")
        self.process_coins()
        if self.money_received > cost:
            change = round(self.money_received - cost, 2)
            print(f"Here is {self.CURRENCY}{change} in change.")
            self.profit += cost
            self.money_received = 0
            return True
        elif self.money_received == cost:
            self.profit += cost
            return True
        else:
            print("Sorry that's not enough money. Money refunded.")
            self.money_received = 0
            return False
