PASSWORD = "python123"

while True:
    guess = input("Enter the password: ")
    if guess == PASSWORD:
        print("Access granted!")
        break
    print("Try again!")