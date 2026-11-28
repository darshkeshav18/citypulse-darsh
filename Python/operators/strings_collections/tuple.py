# TUPLES - is ordered and immutable
student = ("Samhita", 20, "Computer Science", 8.5)

# display the tuple
print("Student details:", student)

# access elements
print("Name:", student[0])
print("Age:", student[1])

# find number of elements
print("Total details:", len(student))

# count occurrences
print("Age occurs:", student.count(20))

# find index
print("Index of 8.5:", student.index(8.5))
