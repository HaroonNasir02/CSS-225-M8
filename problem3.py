# Muhammad Haroon Nasir
# 05/09/25

# Problem 3: A function that takes a list as a parameter, and checks if 5 is in the list or not

# Function to check if 5 is in the list
def check_for_five(lst):
    if 5 in lst:
        print("5 is in the list.")
    else:
        print("5 is not in the list.")

# Example usage
five_list = [1, 2, 3, 5, 7]
no_five_list = [1, 2, 3, 7]
check_for_five(five_list)
check_for_five(no_five_list)