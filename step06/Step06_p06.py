price = ["4.99", "12.50", "3.25", "8.00"]

total = 0
average = 0
for price in price:
  total += float(price)

average = total / len(price)
print(f"Total: {total:.2f}")
print(f"Average: {average:.2f}")