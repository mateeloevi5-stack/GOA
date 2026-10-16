class Product:

  def __init__(self, name, price, quantity):
    self.name = name
    self.price = price
    self.quantity = quantity

  def total_value(self):
    return self.price * self.quantity


products = [
    Product("ლაპტოპი", 2500, 3),
    Product("მაუსი", 50, 10),
    Product("მონიტორი", 600, 2),
    Product("კლავიატურა", 120, 5),
]

most_expensive = max(products, key=lambda p: p.price)

cheapest = min(products, key=lambda p: p.price)

print(
    f"ყველაზე ძვირი პროდუქტია: {most_expensive.name} ({most_expensive.price} ლარი)"
)
print(f"ყველაზე იაფი პროდუქტია: {cheapest.name} ({cheapest.price} ლარი)")