import random

while True:
    dice=random.randint(1,6)
    print(f"You have rolled the dice{dice}")
    if dice == 6:
        print("Game Over")
        break

