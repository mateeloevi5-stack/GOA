user_info = lambda name, surname, age, occupation="უცნობია", city="თბილისი": (
    f"მომხმარებლის პროფილი:"
    f"- სახელი და გვარი: {name} {surname}"
    f"- ასაკი: {age} წლის"
    f"- პროფესია: {occupation}"
    f"- ქალაქი: {city}"
)

print(user_info("გიორგი", "ბერიძე", 25, "პროგრამისტი", "თბილისი"))