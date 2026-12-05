# Assignment 4 - Question 50
# Run this file with Python 3.

# Example package structure:
# mypackage/
#   __init__.py
#   arithmetic.py  (def add(a, b): return a + b)
#   geometry.py    (def square_area(side): return side ** 2)
# Then run this program beside mypackage:
# from mypackage.arithmetic import add
# from mypackage.geometry import square_area
# print(add(2, 3), square_area(4))
def add(a, b):
    return a + b
def square_area(side):
    return side ** 2
print(add(2, 3), square_area(4))
print("See comments for the separate package layout.")
