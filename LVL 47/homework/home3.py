calculate_average = lambda numbers: (
    f"სიის ელემენტების რაოდენობა: {len(numbers)}"
    f"ჯამი: {sum(numbers)}"
    f"საშუალო არითმეტიკული: {sum(numbers) / len(numbers) if numbers else 0}"
)

numbers_list = [10, 20, 30, 40, 50]
print(calculate_average(numbers_list))