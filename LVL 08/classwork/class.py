# pin = "1234"
# balance = 100
# attempts = 3

# while attempts > 0:
#     user_pin = int(input(f"sheiyvanet tqveni pin (dagrchat {attempts} mcdeloba) : "))
#     if user_pin == pin:
#         print("pin sworia")


#     amount = int(input(f"tqvens balancezea {balance} lari. ramdeni laris gamotana gsurt? : "))
#     if amount <= balance:
#         balance -= amount
#         print("tanxis ganagdeba warmatebt dasrulda")
#         print(f"tqven gamoitanet {amount} lari. tqven dagrchat {balance} lari")
#     else:
#         print("shecdoma tqvens balanceze ar aris sakmarisi tanxa")
#     break
# else:
#     attempts -= 1
#     if attempts > 0:
#         print("paroli arasworia scadet tavidan")
#     else:
#         print("mcdelobis raodenoba amoiwura barati daibloka")






pin = 1234 
balance = 100
attempts = 3

while attempts > 0:
    user_pin = float(input(f"sheiyvanet tqveni pin (dagrchat {attempts} mcdeloba): "))
    
    if user_pin == pin:
        print("pin sworia")
        
        amount = float(input(f"tqvens balancezea {balance} lari. ramdeni laris gamotana gsurt? : "))
        
        if amount <= balance:
            balance -= amount
            print("tanxis ganagdeba warmatebit dasrulda")
            print(f"tqven gamoitanet {amount} lari. tqveni darchenili balansia {balance} lari")
        else:
            print("shecdoma: tqvens balanceze ar aris sakmarisi tanxa")
        
        break
        
    else:
        attempts -= 1 
        if attempts > 0:
            print(f"paroli arasworia. scadet tavidan.")
        else:
            print("mcdelobis raodenoba amoiwura. barati daibloka!")



























































































