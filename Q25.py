# Assignment 4 - Question 25
# Run this file with Python 3.

def string_length(text):
    count = 0
    for _ in text:
        count += 1
    return count
print("Length =", string_length(input("Enter text: ")))
