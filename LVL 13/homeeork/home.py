def square_number(num):
    return num ** 2
result = square_number(5)
print(result)

print()

def sashualo(num1, num2, num3):
    return (num1 + num2 + num3) / 3
result = sashualo(10, 15, 20)
print(result)

print()

def is_positive(num):
    return num > 0
print(is_positive(10))
print(is_positive(-5))
print(is_positive(0))

print()

def double_number(num):
    return num * 2
result = double_number(7)
print(result) 

print()

def sum_numbers(num1, num2=10):
    return num1 + num2
print(sum_numbers(5, 4))
print(sum_numbers(5))

print()

def greet(name="Guest"):
    print(f"gamarjoba, {name}!")
greet("mate")

print()

def jami():
    ricxvi1 = float(input("sheiyvanet pirveli ricxvi: "))
    ricxvi2 = float(input("sheiyvanet meore ricxvi: "))
    
    jami = ricxvi1 + ricxvi2
    
    print(f"am ori ricxvis jami: {jami}")
jami()

print()

def momavali_asaki():
    mimdinare_asaki = int(input("sheiyvanet tqveni amjamindeli asaki: "))
    axali_asaki= mimdinare_asaki + 10
    print(f"10 wlis shemdeg tqven iknebit: {axali_asaki} wlis.")
momavali_asaki()

print()

def salami():
    saxeli = input("sheiyvanet tqveni saxeli: ")
    print(f"gamarjoba, {saxeli}!")
salami()

print()

def namravli():
    ricxvi1 = float(input("sheiyvanet pirveli ricxvi: "))
    ricxvi2 = float(input("sheikvanet meore ricxvi: "))
    ricxvi3 = float(input("sheiyvanet mesame ricxvi: "))
    
    namravli = ricxvi1 * ricxvi2 * ricxvi3
    print(f"am sami ricxvis namravlia: {namravli}")
namravli()

print()

def gadayvana():
    celsiusi = float(input("sheiyvanet temperatura celciusebshi: "))
    farenheiti = celsiusi * 9 / 5 + 32
    
    print(f"{celsiusi}celciusi aris: {farenheiti} farenhaiti")
gadayvana()

print()

def gadayvana():
    saatebi = float(input("sheiyvanet saatebis raodenoba: "))
    wutebi = saatebi * 60
    wamebi = saatebi * 3600
    
    print(f"{saatebi} saati aris:")
    print(f"- {wutebi} wuti")
    print(f"- {wamebi} wami")
gadayvana()

print()

def qulebis_sashualo():
    qula1 = float(input("sheiyvanet pirveli qula: "))
    qula2 = float(input("sheiyvanet meore qula: "))
    qula3 = float(input("sheiyvanet mesame qula: "))
    qula4 = float(input("sheiyvanet meotxe qula: "))
    
    sashualo = (qula1 + qula2 + qula3 + qula4) / 4
    
    print(f"am otxi qulis sashualo aris: {sashualo}")
qulebis_sashualo()