print("Celsius  Fahrenheit")

for celsius in range(0, 101, 20):
    fahrenheit = (celsius * 9 / 5) + 32
    print(f"{celsius:<9}{fahrenheit:.1f}")