def calculator(command):
    match command:
        case ('+', a, b):
            return a + b
        case ('-', a, b):
            return a - b
        case ('*', a, b):
            return a * b
        case ('/', a, b):
            if b == 0:
                return "ნულზე გაყოფა არ შეიძლება"
            return a / b
        case _:
            return "უცნობი ოპერაცია"

print(calculator(('+', 15, 5)))