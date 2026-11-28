subjects = {"Math", "Science", "English", "Math"}

# display the set
print("Subjects:", subjects)

# add an element
subjects.add("Python")
print("After adding:", subjects)

# remove an element
subjects.remove("Math")
print("After removing:", subjects)

# check if an element exists
print("Is Science present?", "Science" in subjects)

# display number of elements
print("Total subjects:", len(subjects))
