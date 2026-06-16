student_result = {
     "Alex": 70,
     "Ron": 66,
     "Harry": 58,
     "Sam": 92
 }


marks_list = list(student_result.values())

average = sum(marks_list) / 4
print("Average Marks =", average)


highest_marks = max(marks_list)

for name, marks in student_result.items():
    if marks == highest_marks:
        print("Topper is:", name)
        print("Topper Marks:", marks)




for name, marks in student_result.items():
    if marks >= 90:
         grade = "A"
    elif marks >= 80:
         grade = "B"
    elif marks >= 70:
         grade = "C"
    elif marks >= 60:
        grade = "D"
    else:
         grade = "F"

    print(name, ":", marks, "- Grade", grade)
