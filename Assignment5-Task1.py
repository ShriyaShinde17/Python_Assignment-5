# Program to create a dictionary of student marks and search by name

# Step 1: Create a dictionary of students and their marks
student_marks = {
    "Piyush": 85,
    "Rohini": 78,
    "Shriya": 92,
    "Alice": 74
}

# Step 2: Ask the user for a student's name
name = input("Enter the student's name: ")

# Step 3: Check if the name exists in the dictionary
if name in student_marks:
    print(name + "'s marks:", student_marks[name])
else:
    print("Student not found.")
