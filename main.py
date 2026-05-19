from menu import Menu, MenuItem
from coffee_maker import CoffeeMaker
from money_machine import MoneyMachine
menu = Menu()
items = menu.get_items()[:-1]
money_machine = MoneyMachine()
coffee_maker = CoffeeMaker()
go_on = True
while go_on:
    choice = input(f"What would you like to drink? ({items}):")
    if choice == "":
        continue
    elif choice == "off":
        print("Shutting off...")
        go_on = False
    elif choice == "report":
        coffee_maker.report()
        money_machine.report()
    else:
        drink = menu.find_drink(choice)
        if coffee_maker.is_resource_sufficient(drink) and money_machine.make_payment(drink.cost):
            coffee_maker.make_coffee(drink)


