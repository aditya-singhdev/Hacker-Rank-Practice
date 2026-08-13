# Exercise Time
length = int(input("length of this rectangle?: "))
width = int(input("width of the rectangle?: "))
area = length*width
print(f"If length of the rectangle is {length}cm and width is {width}cm, then area of this rectangle is {area}cm")

# Exercise 2 Shopping Cart Program
# Need to register item,price and quantity
item = input("What item would you like?: ")
price = float(input(f"what is the price of {item}?: "))
quantity = int(input(f"how much of {item} would you like?: "))
total_price = price*quantity
print(f"Your total price of {quantity} {item} is ${total_price}")