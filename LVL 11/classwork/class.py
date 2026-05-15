

my_list = ["nika", "luka", "mate"]
print(f"sawyisi sia: {my_list}")

print()

my_list.extend(["nini", "giorgi"])
print(f"damatebis shemdeg: {my_list}")

print()

my_list.remove("nika")
my_list.remove("luka")
print(f"pirveli 2 is amoshlis shemdeg: {my_list}")

print()

target_value = "mate"
count = my_list.count(target_value)
print(f"mnishvneloba {target_value} gvxvdeba {count}-jer")

print()

print(f"shebrunebamde: {my_list}")
my_list.reverse()
print(f"shebrunebis shemdeg: {my_list}")

print()

my_list.sort(reverse=True)
print(f"klebadobit: {my_list}")

print()

another_list = [100, 200]
combined_list = my_list + another_list
print(f"saboloo gaertianebuli sia: {combined_list}")

print()

copied_list = my_list.copy()
copied_list_2 = my_list[:]
print(f"originali: {my_list}")
print(f"asli: {copied_list}")

print()

my_list.clear()
print(f"gasuftavebuli sia: {my_list}")




















































































