
import random

times = 7
n = 0

def roll_dice():
    return random.randint(1, 6), random.randint(1, 6)

print("----------------------------")
print("Welcome to the Dice Rolling Simulator!")

while n < times:
    user_input = input("Press Enter to roll the dice or 'q' to quit\n").strip().lower()

    if user_input == "q":
        print("Thanks for playing!")
        break
    elif user_input == "":
        d1, d2 = roll_dice()
        n += 1
        print(f"The result of the {n} roll is: {d1}  {d2}")
    else:
        print("Invalid input. Please press Enter or 'q'.")

print(f"The total number of rolls is {n}")


