# Assignment 4 - Question 24
# Run this file with Python 3.

def count_vowels(text):
    return sum(ch.lower() in "aeiou" for ch in text)
print("Vowels =", count_vowels(input("Enter text: ")))
