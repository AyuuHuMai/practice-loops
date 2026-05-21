correct = 7
guess = int(input("Guess a number : "))
while guess != correct:
    print("Wrong Guess")
    guess = int(input("Guess a number : "))
    
print("You Won")
