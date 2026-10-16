class Rectangle:

  def __init__(self, width, height):
    self.width = width
    self.height = height

  def area(self):
    return self.width * self.height

  def perimeter(self):
    return 2 * (self.width + self.height)


# ინსტანციის შექმნა და გამოთვლები
rect = Rectangle(5, 10)
print(f"ფართობი: {rect.area()}")  # 50
print(f"პერიმეტრი: {rect.perimeter()}")  # 30