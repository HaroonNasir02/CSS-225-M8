# Muhammad Haroon Nasir
# 05/09/25

# Problem 1: A function that takes two inputs from a user and prints whether they are equal or not

# Function to check if two values are equal
def check_equality():
    # Take inputs from the user
    value1 = input("Enter the first value: ")
    value2 = input("Enter the second value: ")
    
    # Check for equality
    if value1 == value2:
        print("The two values are equal.")
    else:
        print("The two values are not equal.")

# Call the function
check_equality()