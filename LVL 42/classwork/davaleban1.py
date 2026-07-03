try:
    num1 = float(input("sheiyvanet pirveli ricxvi: "))
    num2 = float(input("sheiyvanet meore ricxvi: "))
    result = num1 / num2
    print(f"nashtis gayofis shedegi - {result}")
except ValueError:
    print("shecdoma: gtxovt sheiyvanet mxolod cifrebi!")
except ZeroDivisionError:
    print("shecdoma: nulze gayofa sheudzlebelia!")