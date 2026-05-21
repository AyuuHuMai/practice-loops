num = 7
guess = int(input("Guess A Number : "))
while guess != num:
    print("Wrong guess")
    guess = int(input("Guess A Number : "))

print("You Won")