player_name = input("Player name:")
points_scored = int(input("Poinst scored:") )

bar = ""
for count in range(points_scored) :
    bar = bar + "*"

print(f"{player_name}: {bar}")