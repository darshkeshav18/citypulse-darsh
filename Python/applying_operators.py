# short report card
# input
name = input("Enter your name: ")
age = int(input("Enter your age: "))
math = int(input("Enter your math marks: "))
science = int(input("Enter your science marks: "))
attendance = float(input("Enter your attendance percentage: "))

# variable type
print("Data type of attendance:", type(attendance))
# string method
print("Name:", name.title())
# type conversion
print("Age as text:", str(age))
# arithmetic operator
total = math + science
print("Average:", total / 2)
# assignment operator
total += 5
print("Total with 5 bonus marks:", total)
# comparison operator
passed = math >= 40
print("Passed math:", passed)
good_attendance = attendance >= 75
# logical operator
print("Passed and good attendance:", passed and good_attendance)
# fstring
print(f"Summary: {name.title()}, age {age}, total {total}.")