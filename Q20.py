# Assignment 4 - Question 20
# Run this file with Python 3.

def reverse_string(text):
    result = ""
    for ch in text:
        result = ch + result
    return result
print(reverse_string(input("Enter text: ")))
