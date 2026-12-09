item = input("Item: ")
price = float(input("Price: "))
quantity = int(input("Quantity: "))

total = price * quantity

print(f"{quantity} {item} cost ${total:.2f}")