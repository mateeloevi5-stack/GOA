cars = {
    "BMW E30": 1988,
    "Toyota Camry": 2015,
    "Mercedes W124": 1991,
    "Tesla Model 3": 2022,
    "Audi 100": 1994
}

old_years = list(filter(lambda item: item[1] < 2000, cars.items()))
print(old_years)