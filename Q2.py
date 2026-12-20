# Question 2: Student Marks Analysis

# Create a list containing five student marks
marks_list = [78, 35, 92, 40, 61]

# Convert the list into a tuple
marks_tuple = tuple(marks_list)

# Display the list and its data type
print("Student Marks List:", marks_list)
print("Data Type of List:", type(marks_list))

# Display the tuple and its data type
print("\nStudent Marks Tuple:", marks_tuple)
print("Data Type of Tuple:", type(marks_tuple))

# Find the highest and lowest marks
print("\nHighest Marks:", max(marks_list))
print("Lowest Marks:", min(marks_list))

# Count students who scored at least 40 marks
pass_count = (
    (marks_list[0] >= 40)
    + (marks_list[1] >= 40)
    + (marks_list[2] >= 40)
    + (marks_list[3] >= 40)
    + (marks_list[4] >= 40)
)

print("Number of Students Scoring at Least 40:", pass_count)

# Check whether all marks are within the range 0 to 100
valid_marks = (
    0 <= marks_list[0] <= 100
    and 0 <= marks_list[1] <= 100
    and 0 <= marks_list[2] <= 100
    and 0 <= marks_list[3] <= 100
    and 0 <= marks_list[4] <= 100
)

print("Are All Marks Valid (0 to 100)?", valid_marks)

# Change one element in the list
marks_list[1] = 50
print("\nList After Changing an Element:", marks_list)

# Try changing one element in the tuple
try:
    marks_tuple[1] = 50
except TypeError:
    print("Tuple elements cannot be changed because tuples are immutable.")

# Observation:
# Lists are mutable, so their elements can be changed.
# Tuples are immutable, so their elements cannot be changed.