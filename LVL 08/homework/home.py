# LEVEL 008 


# DAVALEBA N1

goal = 500
total_saved = 0
days = 0

print(f"tqveni danazogis mizania - {goal} lari.")
print()
while total_saved < goal:
    daily_amount = float(input("ramdeni lari dazoget gdes? "))
    total_saved += daily_amount
    days += 1
    print()
    remaining = goal - total_saved
    if remaining > 0:
        print(f"miznis migwevamde dagrchat - {remaining} lari.")
    else:
        print("gilocavt! mizani migweulia !.")

print("---")
print(f"tqven daagrovet sul {total_saved} lari.")
print(f"miznis misagwevad dagchirdat - {days} dge.")



#DAVALEBA N2

while True:
    password = input("sheqmenit axali pass (minimum 8 simbolo): ")
    
    if len(password) >= 8:
        print("pass warmatebit sheicvala!")
        break
    else:
        print("shecdoma. paroli dzalian moklea sheiyvanet tavidan")



# DAVALEBA N3

kenti_jami = 0

while True:
    ricxvi = int(input("sheiyvanet ricxvi (0-is sheyvana sheacherebs programas): "))
    if ricxvi == 0:
        break
    if ricxvi % 2 != 0:
        kenti_jami += ricxvi
print(f"tqvens mier sheyvanili kenti ricxvebis jamia: {kenti_jami}")



# DAVALEBA N4

import random
kamateli1 = 0
kamateli2 = -1

print("viwyebt kamatlebis gagorebas...")
while kamateli1 != kamateli2:9
    kamateli1 = random.randint(1, 6)
    kamateli2 = random.randint(1, 6)

    print(f"gagorda: {kamateli1} da {kamateli2}")
print(f"gilocavt ! dajda dubli: {kamateli1} - {kamateli2}")



# DAVALEBA N5

n = int(input("sheiyvanet ricxvi n: "))

faktoriali = 1
i = 1
while i <= n:
    faktoriali *= i 
    i += 1 

print(f"{n}-is faqtoriali (!{n}) aris: {faktoriali}")






























































