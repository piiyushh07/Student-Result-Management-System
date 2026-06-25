# Student Result Management System

students = {
    "Aman": 85,
    "Priya": 92,
    "Rahul": 76,
    "Neha": 68,
    "Karan": 55
}

# Display all students
print("Student Marks:")
for name, marks in students.items():
    print(name, ":", marks)

# Average marks
average = sum(students.values()) / len(students)
print("\nAverage Marks:", average)

# Find topper
topper = max(students, key=students.get)
print("Topper:", topper)
print("Top Marks:", students[topper])

# Display grades using list comprehension
grades = [
    (name,
     "A" if marks >= 90 else
     "B" if marks >= 75 else
     "C" if marks >= 60 else
     "D" if marks >= 40 else
     "F")
    for name, marks in students.items()
]

print("\nStudent Grades:")
for name, grade in grades:
    print(name, ":", grade)
