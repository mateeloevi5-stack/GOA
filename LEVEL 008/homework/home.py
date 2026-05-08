# # LEVEL 008 


# # DAVALEBA N1

# goal = 500
# total_saved = 0
# days = 0

# print(f"tqveni danazogis mizania - {goal} lari.")
# print()
# while total_saved < goal:
#     daily_amount = float(input("ramdeni lari dazoget gdes? "))
#     total_saved += daily_amount
#     days += 1
#     print()
#     remaining = goal - total_saved
#     if remaining > 0:
#         print(f"miznis migwevamde dagrchat - {remaining} lari.")
#     else:
#         print("gilocavt! mizani migweulia !.")

# print("---")
# print(f"tqven daagrovet sul {total_saved} lari.")
# print(f"miznis misagwevad dagchirdat - {days} dge.")



# #DAVALEBA N2

# while True:
#     password = input("sheqmenit axali pass (minimum 8 simbolo): ")
    
#     if len(password) >= 8:
#         print("pass warmatebit sheicvala!")
#         break
#     else:
#         print("shecdoma. paroli dzalian moklea sheiyvanet tavidan")



# # DAVALEBA N3

# kenti_jami = 0

# while True:
#     ricxvi = int(input("sheiyvanet ricxvi (0-is sheyvana sheacherebs programas): "))
#     if ricxvi == 0:
#         break
#     if ricxvi % 2 != 0:
#         kenti_jami += ricxvi
# print(f"tqvens mier sheyvanili kenti ricxvebis jamia: {kenti_jami}")



# # DAVALEBA N4

# import random
# kamateli1 = 0
# kamateli2 = -1

# print("viwyebt kamatlebis gagorebas...")
# while kamateli1 != kamateli2:
#     kamateli1 = random.randint(1, 6)
#     kamateli2 = random.randint(1, 6)

#     print(f"gagorda: {kamateli1} da {kamateli2}")
# print(f"gilocavt ! dajda dubli: {kamateli1} - {kamateli2}")



# DAVALEBA N5

# n = int(input("შეიყვანეთ რიცხვი n: "))

# faktoriali = 1
# i = 1
# while i <= n:
#     faktori *= i 
#     i += 1 

# print(f"{n}-ის ფაქტორიალი (!{n}) არის: {faktori}")





# მომხმარებელს შემოჰყავს რიცხვი
n = int(input("შეიყვანეთ რიცხვი n: "))

# ფაქტორიალის საწყისი მნიშვნელობა არის 1
# (რადგან 0-ზე გამრავლება ყველაფერს გაანულებდა)
faktoriali = 1
i = 1

# სანამ მთვლელი (i) ნაკლებია ან ტოლია n-ზე
while i <= n:
    faktoriali *= i  # იგივეა რაც: faktoriali = faktoriali * i
    i += 1           # ვზრდით მთვლელს 1-ით ყოველ ბიჯზე

print(f"{n}-ის ფაქტორიალი (!{n}) არის: {faktoriali}")






























































