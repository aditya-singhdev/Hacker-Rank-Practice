# Game Inventory(Same as shopping cart but for games and how much I've played them)

games = []
hours = []
while True:
    game=input("Enter A Game You Have Played['end' to quit out]: ")
    if game.lower() == "end":
        break
    else:
        hour=input("How Many Hours You Have Played: ")
        games.append(game)
        hours.append(int(hour))
print("-------Game Deck-------")
for game in games:
    print(game, end="  ")
print()
for hour in hours:
    print(hour, end="  ")
print()
print(f"Total hours played between all games{sum(hours)}")