def largest_number(*args):
  if not args:
    return None
  return max(args)


print(largest_number(3, 8, 1, 20, 5))