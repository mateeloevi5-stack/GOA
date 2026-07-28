students = {
    "გიორგი": 85,
    "ნინო": 42,
    "ლუკა": 95,
    "ანა": 38
}

print("თავდაპირველი სტუდენტების მონაცემები:", students)

name = "საბა"
grade = 70
students[name] = grade

print(f"დაემატა ახალი სტუდენტი ({name}):", students)

updated_name = "ნინო"
updated_grade = 60
students[updated_name] = updated_grade

print(f"განახლდა სტუდენტის ({updated_name}) ნიშანი:", students)

passing_score = 50
passed_students = [
    student_name for student_name, student_grade in students.items() 
    if student_grade > passing_score
]

print("საბოლოო განახლებული ლექსიკონი:", students)
print(f"სტუდენტები, რომლებმაც გადალახეს ზღვარი ({passing_score}-ზე მეტი):", passed_students)