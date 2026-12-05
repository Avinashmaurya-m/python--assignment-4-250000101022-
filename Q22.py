# Assignment 4 - Question 22
# Run this file with Python 3.

def largest(items):
    return max(items)
numbers = list(map(float, input("Enter numbers separated by spaces: ").split()))
print("Largest =", largest(numbers))
