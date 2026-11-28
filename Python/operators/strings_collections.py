# strings and collections 

# LISTS - is ordered and mutable 
subjects = ["Math", "Science", "English", "Math"]

# display the list
print("Subjects:", subjects)

# access elements
print("First subject:", subjects[0])

# add an element
subjects.append("Python")
print("After adding:", subjects)

# remove an element
subjects.remove("Math")
print("After removing:", subjects)

# update an element
subjects[0] = "Computer Science"
print("After updating:", subjects)

# display number of subjects
print("Total subjects:", len(subjects))


# TUPLES