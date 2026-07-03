# 2) მომხმარებელს შემოატანინეთ რიცხვი. 
# თუ ის ტექსტს შეიყვანს გაისროლეთ ValueError და დაბეჭდეთ:
# "Please Enter numbers only."


num = float(input("sheiyvanet ricxvi: "))
try:
    number = float(num)
    print(f"tqven sheiyvanet ricxvi : {number}")
except ValueError:
    raise ValueError("gtxovt sheiyvanet mxolod cifrebi")