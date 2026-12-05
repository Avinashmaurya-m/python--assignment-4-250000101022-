# Assignment 4 - Question 38
# Run this file with Python 3.

value = "Global value"
def show():
    value = "Local value"
    print("Inside function:", value)
show()
print("Outside function:", value)
