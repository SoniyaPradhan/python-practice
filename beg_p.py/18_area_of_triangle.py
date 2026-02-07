# calculate area of triangle
# formula: s*(s-a)*(s-b)*(s-c) where s = semi-perimeter

# USE:
# 1. user input
# 2. functions
# 3. f-string

import math

def area_of_triangle(a, b, c):
    # semi-perimeter
    s = (a + b + c) / 2
    # Heron's formula
    area = s * (s - a) * (s - b) * (s - c)
    return area

# User input
a = float(input("Enter side a: "))
b = float(input("Enter side b: "))
c = float(input("Enter side c: "))

# Calculate area
area = area_of_triangle(a, b, c)

# Display result using f-string
print(f"The area of the triangle with sides {a}, {b}, and {c} is {area}")
