weight = input("Enter weight function(K,L): ")
Num = float(input("Your Weight: "))
if weight == "K":
    weight = "Lbs"
    num = Num * 2.205
    print(f"Your weight is {round(num,3)} {weight}.")
elif weight == "L":
    weight = "Kg"
    num = Num / 2.205
    print(f"Your weight is {round(num,3)} {weight}.")
else :
    print(f"{weight} is not a valid unit.")
