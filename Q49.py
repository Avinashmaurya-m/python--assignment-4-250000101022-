# Assignment 4 - Question 49
# Run this file with Python 3.

# Save this function in marks_module.py:
# def average(marks):
#     return sum(marks) / len(marks)
def average(marks):
    return sum(marks) / len(marks) if marks else 0
marks = [80, 75, 90, 85, 70]
print("Average marks =", average(marks))
print("For a separate-module demonstration, put average() in marks_module.py and import it.")
