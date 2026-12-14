count = 0 
total = 0

while True:
    number = int(input("Enter a number (0 to stop): "))

    if number ==0:
        break

    count +=1
    total += number

print(f"You entered {count} number")
print(f"The total is {total}")