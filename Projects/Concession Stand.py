# concession stand program using dictionaries

menu = {"pizza":200,
        "momo":60,
        "chicken":200,
        "pasta":150,
        "pani puri":40,
        "bedrock":1000,
        "fried chicken":250,
        "soup":100,
        "spaghetto":10,
        "donut":75,
        "pastry":110,
        "choco lava":50,
        "waffle":150,}
cart = []
total = 0
print("--------MENU--------")
for key,value in menu.items():
    print(f"{key:10}: {value:.2f}")
print("--------------------")
while True:
    item = input("What would you like(q to quit)?: ").lower()
    if item == "q":
        break
    elif menu.get(item) is not None:
        cart.append(item)
        continue
print("--------------------")
for item in cart:
    total += menu.get(item)
    print(item, end="  ")
print()
print(f"Your total is {total:.2f}")
help(menu)