# Assignment 4 - Question 21
# Run this file with Python 3.

def digit_sum(n):
    n = abs(n)
    total = 0
    while n:
        total += n % 10
        n //= 10
    return total
print(digit_sum(int(input("Enter number: "))))
