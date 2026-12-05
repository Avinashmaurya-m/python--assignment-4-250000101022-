# Assignment 4 - Question 48
# Run this file with Python 3.

import math
x = float(input("Enter x: "))
print("Expression sqrt(x) + x^2 =", math.sqrt(x) + x**2 if x >= 0 else "x must be non-negative")
