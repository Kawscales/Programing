total = 0

for count in range(3):
    score = int(input("Test score: ") )
    total = total + score

average = total / 3
print(f"Average: {average:.1f}")