def start_finish_decorator(func):
  def wrapper(*args, **kwargs):
    print("Starting...")
    result = func(*args, **kwargs)
    print("Finished!")
    return result

  return wrapper


@start_finish_decorator
def say_hello():
  print("გამარჯობა!")


say_hello()