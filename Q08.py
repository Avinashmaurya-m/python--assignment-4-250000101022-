# Assignment 4 - Question 8
# Run this file with Python 3.

import math
a = int(input("First number: "))
b = int(input("Second number: "))
g = math.gcd(a, b)
l = abs(a*b) // g if g else 0
print("GCD =", g, "LCM =", l)
