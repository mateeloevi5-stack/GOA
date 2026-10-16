def print_info(**kwargs):
  for key, value in kwargs.items():
    print(f"{key}: {value}")


print_info(name="Goga", age=20, city="Tbilisi")