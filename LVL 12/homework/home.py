name = "gEorGe"
fixed_name = name.lower().capitalize()
print(fixed_name)

print()

email = "example@gmail.com"
is_valid = email.endswith(".com")
print(is_valid) 

print()

password = "   pass123   "
cleaned_password = password.strip()
print(cleaned_password)

print()

text = "i love javascript"
new_text = text.replace("javascript", "python")
print(new_text)

print()

text = "vashli,banani,atami,msxali"
products_list = text.split(",")
list_length = len(products_list)
print("sia:", products_list) 
print("raodenoba:", list_length)

print()

date_parts = ['2026', '05', '15']
result = '/'.join(date_parts)
print(result)

print()

text = "saswrafo shetyobineba! shecdoma sistemashi!"
position = text.find("shecdoma")
print(position)

print()

phone = input("chaweret telefonis nomeri: ")
if phone.isdigit():
    print("monacemebi migebulia.")
else:
    print("shecdoma ! gamoiyenet mxolod cifrebi.")

print()

text = "ai ia, kargad iareo"
count_a = text.count("a")
print(count_a)

print()

url = "https://example.com"
if url.startswith("https://"):
    print("bmuli usafrtxoa.")
else:
    print("bmuli ar aris usafrtxo")