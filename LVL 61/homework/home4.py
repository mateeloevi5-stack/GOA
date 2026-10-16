class Dog:

  def __init__(self, breed, age, color):
    self.breed = breed
    self.age = age
    self.color = color

  def make_sound(self):
    print(f"{self.breed} ამბობს: ყეფს - ჰავ-ჰავ!")

  def bark(self):
    print(f"{self.age} years old {self.breed} is barking")


dog1 = Dog("გერმანული ნაგაზი", 3, "შავი-ყავისფერი")
dog2 = Dog("ჰასკი", 2, "თეთრი")

print(f"ძაღლი 1: ჯიში - {dog1.breed}, ასაკი - {dog1.age}, ფერი - {dog1.color}")
dog1.make_sound()
dog1.bark()

print("-" * 30)

print(f"ძაღლი 2: ჯიში - {dog2.breed}, ასაკი - {dog2.age}, ფერი - {dog2.color}")
dog2.make_sound()
dog2.bark()