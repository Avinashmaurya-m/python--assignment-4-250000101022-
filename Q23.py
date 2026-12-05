# Assignment 4 - Question 23
# Run this file with Python 3.

def average(items):
    return sum(items) / len(items) if items else 0
numbers = list(map(float, input("Enter numbers: ").split()))
print("Average =", average(numbers))
