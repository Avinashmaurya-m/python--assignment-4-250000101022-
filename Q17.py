# Assignment 4 - Question 17
# Run this file with Python 3.

def factorial(n):
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result
n = int(input("Enter a non-negative integer: "))
print(factorial(n) if n >= 0 else "Invalid input")
