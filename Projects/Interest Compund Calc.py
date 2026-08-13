# Interest Compound Calculator
initial_money = 0
rate_of_interest = 0
time = 0
while initial_money <= 0:
    initial_money=int(input("Enter an initial money to start investing: "))
    if initial_money <= 0:
        print("Initial Investing money should be greater than 0")
while rate_of_interest <= 0:
    rate_of_interest=int(input("Enter the rate of interest: "))
    if rate_of_interest <= 0:
        print("Rate of interest should be greater than 0")
while time <= 0:
    time=int(input("Enter a time in years: "))
    if time <= 0:
        print("Time should be greater than 0")
print(f"In {time} years your investments will be {initial_money*pow((1+rate_of_interest/100),time):.2f}")