import math

print("Calculation of the circumference of a circle")

def circumference_calc(r):
    c = 2 * r * math.pi
    return c

# Keep asking until we get a valid, positive radius
while True:
    try:
        r = float(input("Insert the radius of the circle:\n"))
        if r < 0:
            print("Radius cannot be negative. Please try again.")
            continue
        if r == 0:
            print("Radius cannot be zero. Please try again.")
            continue
        break
    except ValueError:
        print("Please enter a valid number.")

cir = circumference_calc(r)
print(f"The circumference of the given circle is {cir:.2f}")
