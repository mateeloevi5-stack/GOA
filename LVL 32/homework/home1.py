point = (10, 20)
x, y = point
print(f"x: {x}, y: {y}")


numbers = (1, 2, 3, 4, 5)
first, *middle, last = numbers
print(f"First: {first}")
print(f"Middle (as list): {middle}")
print(f"Last: {last}")


def calculate_area(width, height):
    return width * height

dimensions = (5, 10)
result = calculate_area(*dimensions)
print(f"Area result: {result}")