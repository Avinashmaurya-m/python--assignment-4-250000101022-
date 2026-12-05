# Assignment 4 - Question 16
# Run this file with Python 3.

def greatest(a, b, c):
    return max(a, b, c)
x, y, z = map(float, input("Enter three numbers: ").split())
print("Greatest =", greatest(x, y, z))
