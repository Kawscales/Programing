while True:
    number = int(input("Enter a number (0 to stop) "))

    if number ==0:
        print("All done.")
        break
    elif number > 0:
        print("Positive")
    else:
        print("Negative")