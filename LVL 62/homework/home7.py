class Vehicle:
    def __init__(self, brand, year, color, horsePower):
        self.brand = brand
        self.year = year
        self.color = color
        self.horsePower = horsePower

    def drive(self):
        print(f"{self.color} {self.brand} is going")

    def stop(self):
        print(f"{self.color} {self.brand} is stopping")


class Car(Vehicle):
    def __init__(self, brand, year, color, horsePower, doors=4):
        super().__init__(brand, year, color, horsePower)
        self.doors = doors

    def honk(self):
        print(f"{self.brand}: Beep beep!")

    def open_trunk(self):
        print(f"{self.color} {self.brand}-ის საბარგული გაიხსნა")


class Motorcycle(Vehicle):
    def wheelie(self):
        print(f"{self.color} {self.brand} წინა ბორბალზე დგას!")

    def turbo_boost(self):
        print(f"{self.brand}-ს {self.horsePower} ცხენის ძალა აქვს და სიჩქარეს უმატებს!")


class Bike(Vehicle):
    def ring_bell(self):
        print(f"{self.color} {self.brand}: რინგ-რინგ!")

    def pedal(self):
        print(f"{self.color} {self.brand}-ზე პედლებს ატრიალებენ")


car = Car("BMW", 2022, "შავი", 250)
car.drive()
car.honk()
car.open_trunk()
car.stop()

moto = Motorcycle("Yamaha", 2021, "წითელი", 120)
moto.drive()
moto.wheelie()
moto.turbo_boost()
moto.stop()

bike = Bike("Trek", 2020, "ლურჯი", 0)
bike.drive()
bike.ring_bell()
bike.pedal()
bike.stop()