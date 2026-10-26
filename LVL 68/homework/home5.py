class Product:
    discount_rate = 0.0

    def __init__(self, name, price):
        self.name = name
        self.price = price

    @classmethod
    def set_discount_rate(cls, new_rate):
        cls.discount_rate = new_rate

    def get_discounted_price(self):
        return self.price * (1 - self.discount_rate)