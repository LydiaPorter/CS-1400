your_grade = input("Enter your numerical grade: ")
#float(your_grade)
if your_grade >= "94":
    print("Your grade is a(n) A.")
elif your_grade < "94" and your_grade >= "90":
    print("Your grade is a(n) A-.")
elif your_grade < "90" and your_grade >= "87":
    print("Your grade is a B+.")
elif your_grade < "87" and your_grade >= "84":
    print("Your grade is a B.")
elif your_grade < "84" and your_grade >= "80":
    print("Your grade is a B-.")
elif your_grade < "80" and your_grade >= "77":
    print("Your grade is a C+.")
elif your_grade < "77" and your_grade >= "74":
    print("Your grade is a C.")
elif your_grade < "74" and your_grade >= "70":
    print("Your grade is a C-.")
elif your_grade < "70" and your_grade >= "67":
    print("Your grade is a D+.")
elif your_grade < "67" and your_grade >= "64":
    print("Your grade is a D.")
elif your_grade < "64" and your_grade >= "61":
    print("Your grade is a D-.")
elif your_grade < "61":
    print("Your grade is an F.")
else:
    print("Please enter a valid numerical grade.")