# HOMEWORK



# DAVALEBA N1

scores = [45, 72, 95, 30, 88, 91, 51, 65]

total = 0

print("studentebis shedegebi:")
print("--------------------")

for score in scores:
    total += score 
    
    if score < 51:
        status = "chaichra"
    elif 51 <= score <= 90:
        status = "chabarda"
    else:
        status = "friadi"
    
    print(f"qula: {score} - statusi: {status}")

average = total / len(scores)

print("--------------------")
print(f"sashualo qula: {average}")

#
print()
print()
print()
#

# DAVALEBA N2

numbers = [10, 25, 4, 11, 50]

total_sum = 0

for num in numbers:
    total_sum += num  

print(f"ricxvebis jami aris: {total_sum}")

#
print()
print()
print()
#

# DAVALEBA N3

numbers = [1, 5, 12, 7, 20, 3, 9, 14, 8, 10]

if 7 in numbers:
    print("ricxvi 7 siashia!")
else:
    print("ricxvi 7 siashi ar moizebna.")

#
print()
print()
print()
#

# DAVALEBA N4

mixed_list = [10, "Python", 3.14, True, "studenti", 42, False, "Hello"]

count = len(mixed_list)

print(f"mocemuli sia: {mixed_list}")
print(f"siashi sul aris {count} elementi.")

#
print()
print()
print()
#

# DAVALEBA N5

numbers = [12, 45, 23, 89, 33, 105, 56]

max = numbers[0]

for num in numbers:
    if num > max:
        max = num

print(f"yvelaze didi mnishvnelobaa: {max}")

#
print()
print()
print()
#

# DAVALEBA N6

names = ["ani", "giorgi", "luka", "mariami", "Daviti"]

for name in names:
    print(f"gamarjoba, {name}!")

#
print()
print()
print()
#

# DAVALEBA N7

numbers = [1, 2, 3, 2, 4, 2, 5]
count = 0
for num in numbers:
    if num == 2:
        count += 1
print(f"ricxvi 2 meordeba {count}-jer")

#
print()
print()
print()
#

# DAVALEBA N8

numbers = [15, 0, -8, 42, -124]
min = numbers[0]

for num in numbers:
    if num < min:
        min = num 

print(f"yvelaze patara ricxvia: {min}")


































































































































































































































