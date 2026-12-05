# Assignment 4 - Question 34
# Run this file with Python 3.

def count_case(text):
    upper = sum(ch.isupper() for ch in text)
    lower = sum(ch.islower() for ch in text)
    return upper, lower
print(count_case(input("Enter text: ")))
