# davaleba LEVEL 007 



# DAVALEBA N1

dadebiti = 0
uaryofiti = 0
print("gtxovt sheiyvanet 5 ricxvi")
print()
for i in range(5):
    number = float(input(f"sheiyvanet {i + 1} ricxvi: "))
    if number > 0:
        dadebiti += 1
    elif number < 0:
        uaryofiti += 1
print()
print("analizis shedegi")
print()
print(f"dadebiti ricxvebis raodenobaa: {dadebiti}")
print(f"uaryofiti ricxvebis raodenobaa: {uaryofiti}")



# DAVALEBA N2

x = int(input("sheiyvanet tqventvis sasurveli ricxvi: "))
jami = 0
for i in range(1, x + 1):
    if i % 2 == 0:  
        jami += i 

print(f"1-dan {x}-mde luwi ricxvebis jamia: {jami}")




# DAVALEBA N3

saidumlo_ricxvi = 7
savaraudo_ricxvi = int(input("gamoicanit ricxvi 1-dan 10-mde: "))

if savaraudo_ricxvi == saidumlo_ricxvi:
    print("gilocav! tqven gamoicanit ricxvi")
else:
    print(f"samwuxarod tqven ver gamoicanit. chemi ricxvi iyo {saidumlo_ricxvi}.")




# DAVALEBA N4

ricxvi1 = float(input("sheiyvanet pirveli ricxvi: "))
ricxvi2 = float(input("sheiyvanet meore ricxvi: "))
ricxvi3 = float(input("sheiyvanet meoore ricxivi: "))

sashualo = (ricxvi1 + ricxvi2 + ricxvi3) / 3
print(f"sashualo qulaa: {sashualo}")
if sashualo > 50:
    print("Passed")
else:
    print("Failed")



# DAVALEBA N5

for i in range(1, 21):
    if i % 3 == 0:
        print("Fizz")
    else:
        print(i)



# DAVALEBA N6

ricxvi = float(input("sheiyvanet dadebiti ricxvi: "))
while ricxvi <= 0:
    print("shecdoma! tqvens mier sheyvanili ricxvi ar aris dadebiti an udris 0-s.")
    ricxvi = float(input("gtxovt tavidan sheiyvanot dadebiti ricxvi: "))

print(f"tqveni ricxvia: {ricxvi}")



# DAVALEBA N7

luwi = 0
kenti = 0

print("sheiyvanet 6 ricxvi:")
print()
for i in range(6):
    ricxvi = int(input(f"sheiyvanet me-{i+1} ricxvi: "))
    
    if ricxvi % 2 == 0:
        luwi += 1 
    else:
        kenti += 1 
print()
print("_shedegebi_")
print()
print(f"luwi ricxvebis raodenoba: {luwi}")
print(f"kenti ricxvebis raodenoba: {kenti}")



# DAVALEBA N8

max_ricxvi = float(input("sheiyvanet 1-li ricxvi: "))
for i in range(2, 6):
    ricxvi = float(input(f"sheiyvanet me-{i} ricxvi: "))
    if ricxvi > max_ricxvi:
        max_ricxvi = ricxvi
print(f"yvelaze didi ricxvia: {max_ricxvi}")























































