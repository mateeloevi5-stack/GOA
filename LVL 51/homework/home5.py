def print_user_info(name, age, *args):
  print(f"სახელი: {name}, ასაკი: {age}")
  print(f"დამატებითი არგუმენტები (*args): {args}")


print_user_info("გიორგი", 25, "თბილისი", "პროგრამისტი", "Python")