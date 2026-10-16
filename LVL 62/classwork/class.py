# # შექმენით Person კლასი (name, age).
# # შემდეგ შექმენით Student კლასი, რომელიც ამატებს grade-ს და super()-ით ინიციალიზაციას აკეთებს.

# class person:
#     def __init__(self, name , age):
#         self.name = name
#         self.age = age

# class student(person):
#     def __init__(self, name, age, grade):
#         super().__init__(name, age)
#         self.grade = grade

# Student = student("mate", 16 , "62 level")
# print(Student.name)
# print(Student.age)
# print(Student.grade)




# შექმენით Shape კლასი area() მეთოდით რომელიც დააბრუნებს საწყისად 0-ს (return 0).
# შემდეგ შექმენით Rectangle კლასი (width, height), რომელიც super()-ს გამოიყენებს და მოახდენს area() მეთოდის override-ს.

class shape:
    def area(self):
        return 0

class rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

x = rectangle(5,4)
print(x.area())
