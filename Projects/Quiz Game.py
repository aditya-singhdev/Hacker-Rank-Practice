#Python Quiz Game

Questions = ()
Options = ()
Answers = ((),(),(),(),())
Guesses = []
solve = 0
question_num = 0

for question in Questions:
    print("--------------------")
    print(question)
    for options in Options[question_num]:
        print(options)
        guess = input("Enter(A. B. C. D.): ").upper()
        Guesses.append(guess)
    if guess == Answers[question_num]:
        solve += 1
        print("CORRECT!")
    else:
        print("INCORRECT!")
        print(f"{Answers[question_num]} IS THE CORRECT ANSWER!")
    question_num += 1

print("--------------------")
print("      RESULTS       ")
print("--------------------")

print("Answers: ",end = "")
for answer in Answers:
    print(answer,end = "  ")
print()
print("Guesses: ",end = "")
for guess in Guesses:
    print(guess,end = "  ")
print()
final_score = int(solve/len(Guesses)*100)
print(f"Final Score: {final_score}%")