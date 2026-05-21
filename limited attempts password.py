password = "python123"
attempts = 0
while attempts < 3:
    user = input("Enter your password : ")
    
    if user == password:
        print("Access Granted")
        break

    else:
        attempts += 1
        print("wrong password")
        print("Attempts :", attempts)

print("Account Banned")

