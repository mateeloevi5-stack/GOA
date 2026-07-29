try:
    num1 = float(input("შეიტანეთ პირველი რიცხვი: "))
    num2 = float(input("შეიტანეთ მეორე რიცხვი: "))
    
    result = num1 / num2
    print(f"შედეგი: {result}")

except ZeroDivisionError:
    print("Can’t divide a number by 0.")