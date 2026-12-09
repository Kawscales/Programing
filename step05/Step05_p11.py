first = int(input("First number: "))
second = int(input("Second number: "))

if first > second:
    print(f"The bigger number is {first}")
elif second > first:
    print(f"The bigger number is {second}")
else:
    print("Both numbers are equal")