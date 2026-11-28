# DICTIONARIES - is unordered and mutable
student = {
    "name": "Samhita",
    "age": 20,
    "course": "Computer Science",
    "cgpa": 8.5
}

# display the dictionary
print("Student details:", student)

# access values
print("Name:", student["name"])
print("Age:", student.get("age"))

# add a new key-value pair
student["city"] = "Bangalore"
print("After adding:", student)

# update a value
student["age"] = 21
print("After updating:", student)

# display number of items
print("Total details:", len(student))
