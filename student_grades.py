name = input("Enter student name: ")

grade1 = float(input("Enter first subject grade: "))
grade2 = float(input("Enter second subject grade: "))
grade3 = float(input("Enter third subject grade: "))

total = grade1 + grade2 + grade3
average = total / 3

print("\nStudent Name:", name)
print("Total Grades:", total)
print("Average:", average)

if average >= 90:
    print("Grade: A")
elif average >= 80:
    print("Grade: B")
elif average >= 70:
    print("Grade: C")
elif average >= 60:
    print("Grade: D")
else:
    print("Grade: F")
