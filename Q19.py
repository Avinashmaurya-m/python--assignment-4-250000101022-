# Assignment 4 - Question 19
# Run this file with Python 3.

def is_palindrome(text):
    cleaned = text.replace(" ", "").lower()
    return cleaned == cleaned[::-1]
print(is_palindrome(input("Enter text: ")))
