# if and if-else statements
marks = int(input("Enter your marks: "))
attendance = float(input("Enter your attendance percentage: "))

# if statement
if marks >= 40:
    print("You passed!")

# if-else statement
if attendance >= 75:
    print("Your attendance is good.")
else:
    print("Your attendance is low.")

# if-elif-else statement
if marks >= 90:
    print("Grade: A")
elif marks >= 75:
    print("Grade: B")
elif marks >= 40:
    print("Grade: C")
else:
    print("Grade: F")

# if with logical operators
if marks >= 40 and attendance >= 75:
    print("You are eligible for the exam.")
else:
    print("You are not eligible for the exam.")

# if with an fstring
if marks > 100 or marks < 0:
    print(f"{marks} is not a valid mark.")
else:
    print(f"You scored {marks} marks with {attendance}% attendance.")