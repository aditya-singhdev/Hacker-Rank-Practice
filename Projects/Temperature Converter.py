unit = input("Is this temperature in Celsius or Fahrenheit(C/F): ")
Num = float(input("Enter the temperature: "))
if unit == "C":
    temp = round((Num*9)/5 + 32,1)
    unit = "F"
    print(f"Your Temperature after converted is {temp} in {unit}.")
elif unit == "F":
    temp = round((Num-32)*5/9,1)
    unit = "C"
    print(f"Your Temperature after converted is {temp} in {unit}.")
else:
    print(f"{unit} is not valid.")
