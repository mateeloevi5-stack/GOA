class Apartment:
    discount_rate = 0.0

    def __init__(self, address, price):
        self.address = address
        self.price = price

    @classmethod
    def set_discount_rate(cls, new_rate):
        cls.discount_rate = new_rate

    def get_discounted_price(self):
        return self.price * (1 - Apartment.discount_rate)

apartment1 = Apartment("ჭავჭავაძის გამზირი", 100000)

Apartment.set_discount_rate(0.1)

print("ფასი ფასდაკლებით:", apartment1.get_discounted_price())