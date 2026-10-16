def sum(*args):
    total = 0
    for num in args:
        if num % 2 == 0:
            total += num
    print(total)

sum(1, 2, 3, 4, 5, 6, 7, 8)