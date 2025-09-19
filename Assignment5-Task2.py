# Program to demonstrate list slicing and reversing

# Step 1: Create a list of numbers from 1 to 10
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print("Original list:", numbers)

# Step 2: Extract the first five elements
first_five = numbers[:5]
print("Extracted first five elements:", first_five)

# Step 3: Reverse the extracted elements
reversed_list = first_five[::-1]
print("Reversed extracted elements:", reversed_list)
