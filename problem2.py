# Muhammad Haroon Nasir
# 05/09/25

# Problem 2: This program defines a program that asks for 2 integer inputs, and computes the sum, then prints wether sum is greater than, less than
# or equal to 10

# Function to check the sum of two numbers
def sum_check():
    # Take inputs from the user and convert to integers
    num1 = int(input("Enter the first number: "))
    num2 = int(input("Enter the second number: "))
    
    # Calculate the sum
    total = num1 + num2
    
    # Compare the sum to 10
    if total > 10:
        print("The sum is greater than 10.")
    elif total < 10:
        print("The sum is less than 10.")
    else:
        print("The sum is equal to 10.")

# Call the function
sum_check()