def divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return "შეცდომა: ნულზე გაყოფა შეუძლებელია!"

print(divide(10, 2))
print(divide(5, 0))