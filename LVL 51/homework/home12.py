def welcome_decorator(func):
  def wrapper(*args, **kwargs):
    print("Welcome!")
    return func(*args, **kwargs)

  return wrapper


@welcome_decorator
def greet(name):
  print(f"გამარჯობა, {name}!")


greet("ანი")