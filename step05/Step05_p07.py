bill_amount = float(input("Bill amount: "))
tip_percent = float(input("Tip percent: "))

tip = bill_amount * (tip_percent / 100)
total = bill_amount + tip

print(f"Tip:   ${tip:.2f}")
print(f"Total: ${total:.2f}")