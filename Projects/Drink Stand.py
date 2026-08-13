menu = {"Water":15,
        "milk":30,
        "coffee":40,
        "cold coffee":50,
        "tea":15,
        "soda":10,
        "shakes":100,
        "juices":20,}

cart = []
total = 0
budget = int(input("What is your budget?: "))
print("Welcome to the Drink Stand!")
print("--------MENU--------")
is_running = True
for key,value in menu.items():
        print(f"{key:10}: {value:.2f}")
print("--------------------")
while is_running:
        drink = input("Which drink would you like to buy(q to quit)?: ").lower()
        if drink == "q":
                break
        elif menu.get(drink) is not None:
                cart.append(drink)
                continue
print("--------------------")
for drink in cart:
        total += menu.get(drink)
        print(drink,end = "  ")
while budget > total:
        print("Your order cost is out of budget")
        over = budget - total
        if input("Would like to remove any drinks?[y/n]: ").lower() == "y".lower():
                for key in cart:
                        print(f"{key:10}", end = "  ")
                        print()

print()
print(f"Your total is {total:.2f}")
