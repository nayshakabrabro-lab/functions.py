# Program to calculate the circumference of a circle

def circumference(radius):
    return 2 * 3.14 * radius

r = int(input("Enter the radius of the circle: "))

c = circumference(r)

print("Radius =", r)
print("Circumference of the circle =", c)