
def winadadeba(saxeli, asaki, qalaqi, profesia, hobi):
    print(f"gamarjoba me var {saxeli}, {asaki} wlis vcxovrob {qalaqi}shi, chemi profesiaa {profesia} da tavisufal dros miyvars {hobi}.")

print("upasuxet ramodenime kitxvas:")
saxeli = input("sheiyvanet saxeli: ")
asaki = input("sheiyvanet asaki: ")
qalaqi = input("sheiyvanet qalaqi: ")
profesia = input("sheiyvanet profesia: ")
hobi = input("sheiyvanet hobi: ")

winadadeba(saxeli, asaki, qalaqi, profesia, hobi)









def mandzilis_gadayvana(kilometri):
    metri = kilometri * 1000
    santimetri = metri * 100
    
    print(f"{kilometri} kilometri aris: ")
    print(f"{metri} metri")
    print(f"{santimetri} santimetri")

km = float(input("sheiyvanet mandzili kilometrebshi: "))

mandzilis_gadayvana(km)