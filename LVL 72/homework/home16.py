products = {
    'ვაშლი': 2.5,
    'ყავა': 5.0,
    'რძე': 3.2,
    'შოკოლადი': 4.0,
    'კალამი': 1.5,
    'წიგნი': 12.0
}

expensive_products = [name for name, price in products.items() if price > 3.0]

print("პროდუქტები, რომელთა ფასი 3 დოლარზე მეტია:", expensive_products)