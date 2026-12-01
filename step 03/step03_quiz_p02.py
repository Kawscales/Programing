age = int(input("Age: "))

if age < 13:
    price = 5
elif age < 65:
    price = 7
else:
    price = 10

print(f"Ticket price: ${price}")