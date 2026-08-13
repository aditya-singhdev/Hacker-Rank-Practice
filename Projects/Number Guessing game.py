import random
num_check = True
is_running = True
guesses = 0
print("Welcome to the Number Guessing Game!")
while num_check:
    lowest_num = int(input("Please enter a number to be the low end: "))
    highest_num = int(input("Please enter a number to be the high end: "))
    if lowest_num > highest_num:
        print(f"{lowest_num} is higher than {highest_num}")
        print("Please, correct it.")
        continue
    elif lowest_num == highest_num:
        print(f"Both, {lowest_num} and {highest_num} cannot be equal!")
        print("For the game to work")
        print("Please, correct it.")
        continue
    else:
        answer = random.randint(lowest_num, highest_num)
        num_check = False
print(f"Pick a number between {lowest_num} and {highest_num}")
while is_running:
    guess = input("Please enter your guess: ")
    if guess.isdigit():
        guess = int(guess)
        if guess < lowest_num or guess > highest_num:
                print(f"Your guess is out of range!")
                print(f"Please, correct it.")
                guesses += 1
        elif guess > answer:
                print(f"Your guess is too high!")
                guesses += 1
        elif guess < answer:
                print(f"Your guess is too low!")
                guesses += 1
        else:
            print(f"Your guess is correct!")
            is_running = False
    else:
        print("Your guess is invalid")
        print(f"Please choose between range {lowest_num} and {highest_num}")
        guesses += 1

print(f"You guessed {guesses} times!")