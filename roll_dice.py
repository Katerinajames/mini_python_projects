
import random

times = 7  # The times we want our dices to roll
n = 0  # Our counter

def roll_dice():
    d1 = random.randint(1, 6)
    d2 = random.randint(1, 6)
    return d1, d2

print("----------------------------")
print("Welcome to the Dice Rolling Simulator!")

while n < times:
    user_input = input("Press Enter to roll the dice or q to quit\n")

    if user_input == "q":
        print("Thanks for playing")
        break
    elif user_input == '':
        d1, d2 = roll_dice()
        n = n + 1
        print(f"The result of the {n} roll is {d1} {d2}")
    else:
        print("Invalid input")

print(f"The total number of the rolls is {n}")
