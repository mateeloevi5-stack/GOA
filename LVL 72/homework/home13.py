students = {
    'გიორგი': 85,
    'ნინო': 42,
    'ლუკა': 90,
    'მარიამი': 48,
    'დათო': 65
}

print("თავდაპირველი ლექსიკონი:", students)

students['ანი'] = 75

students['ნინო'] = 55

print("განახლებული ლექსიკონი:", students)

passed_students = [name for name, grade in students.items() if grade > 50]

print("სტუდენტები, რომელთა ნიშანიც 50-ზე მეტია:", passed_students)