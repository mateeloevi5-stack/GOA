numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

squares = [num ** 2 for num in numbers]
print("რიცხვების კვადრატები:", squares)

even_squares = [num ** 2 for num in numbers if (num ** 2) % 2 == 0]
print("მხოლოდ ლუწი კვადრატები:", even_squares)