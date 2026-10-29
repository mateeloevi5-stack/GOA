#1
person = ("გიორგი", 25, "თბილისი")

name, age, city = person

print(name)
print(age)
print(city)


#2
numbers = (1, 2, 3, 4, 5)

first, *middle, last = numbers

print(first)
print(middle)
print(last)


#3
colors = ("red", "green", "blue", "yellow")

*primary_colors, last_color = colors

print(primary_colors)
print(last_color)