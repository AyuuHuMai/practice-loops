correct = "python123"
attempts = 1
user = input("Enter Your Password : ")
while user != correct:
    print("Wrong Password")
    attempts += 1
    print("Attempts", attempts)
    user = input("Enter Your Password : ")
    
print("Access Granted")

