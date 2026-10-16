def count_even(*args):
  return sum(1 for num in args if num % 2 == 0)


print(count_even(2, 7, 10, 15, 18))