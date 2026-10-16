def dash_decorator(func):
  def wrapper(*args, **kwargs):
    print("--------------------")
    result = func(*args, **kwargs)
    print("--------------------")
    return result

  return wrapper


@dash_decorator
def show_message():
  print("მნიშვნელოვანი ინფორმაცია")


show_message()