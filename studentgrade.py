students = {} #making a empty dictionary

# Adding students
while True:   #geting  names from the user
    name = input("Enter student name: ")
    marks = [] #makig an empty list
    for i in range(1, 4):#getting marks from the user
        mark = int(input(f"Enter marks for Subject {i}: "))
        marks.append(mark)
    students[name] = marks #saving name and marks in dictionary
    print(f"✅ {name} saved!")

    another = input("Add another student? (Yes/No): ") #it is for adding extra student or not!
    if another == "No":
        break

# Showing grades
print("\n" + "="*40)
print("📊 STUDENT GRADE REPORT")
print("="*40)

for name, marks in students.items():
    percentage = sum(marks) / len(marks)

    if percentage >= 90:
        grade = "A ⭐"
    elif percentage >= 80:
        grade = "B 👍"
    elif percentage >= 70:
        grade = "C 😊"
    elif percentage >= 60:
        grade = "D ⚠️"
    else:
        grade = "F ❌"

    print(f"👤 {name} | Marks: {marks} | Percentage: {percentage:.1f} | Grade: {grade}")

print("="*40)
