numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

squares = []

for number in numbers:
    squared_value = number ** 2
    squares.append(squared_value)

even = []

for sq in squares:
    if sq % 2 == 0:
        even.append(sq)

print("მთლიანი დამუშავების შედეგები:")
print(f"1. საწყისი სია: {numbers}")
print(f"2. კვადრატების სია: {squares}")
print(f"3. მხოლოდ ლუწი კვადრატების სია: {even}")