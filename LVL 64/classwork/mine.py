# # Multi-level inheritance

# # შექმენით კლასი Gadgets, რომელსაც ეყოლება შვილი კლასი Phone-ი. 
# # აიღეთ Phone კლასი, დაუმატეთ რამდენიმე თვისება და ერთი მეთოდი, რომელიც გამოიტანს: 'Calling'-ს. და მშობელ კლასად გადაეცით Ios და Android კლასებს


class Gadgets:
    def __init__(self, brand,Color):
        self.brand = brand

class Phone(Gadgets):
    def __init__(self, brand, Color):
        super().__init__(brand)
        self.Color = Color

    def call(self):
        print("Calling")

class Ios(Phone):
    pass

class Android(Phone):
    pass

Iphone = Ios("Black")
Samsung = Android("Samsung", "Gray")

Iphone.call()
Samsung.call()



# Multiple Level Inheritence

# შექმენით კლასი VacuumCleaner, რომელსაც ექნება Vacuum მეთოდი.
# ასევე, შექმენით Robot კლასი, რომელსაც ექნება DetectObstacle მეთოდი.

# საბოლოოდ, შექმენით RobotVacuum კლასი, რომელიც მიიღებს VacuumCleaner და Robot -ის მეთოდებს მემკვიდრეობით.   

# class VacuumCleaner:
#     def Vacuum(self):
#         print("Cleaning")
# class Robot:
    