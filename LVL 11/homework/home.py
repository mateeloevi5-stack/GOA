# HOMEWORK

print("____D_A_S_A_W_Y_I_S_I____")
print()
print()

# DAVALEBA N1
print("DAVALEBA N1")
print()

list = [12, 7, 19, 24, 33, 40, 55]
even = []
for number in list:
    if number % 2 == 0:
        even.append(number)
print(even)

print()
print("--------------------")
print()


# DAVALEBA N2
print("DAVALEBA N2")
print()

brands = ["lacoste", "puma", "nike" , "adidas", "polo"]
if 'nike' in brands:
    position = brands.index('nike')
    print(f"nike napovnia index: {position}")
else:
    brands.append('nike')
    print("nike ar iyo siashi da daemata boloshi.")
    print("ganaxlebuli sia:", brands)

print()
print("--------------------")
print()


# DAVALEBA N3
print("DAVALEBA N3")
print()

names = ['Giorgi', 'Anano', 'Nino', 'Luka', 'Anano', 'Mariam']
while names.count('Anano') > 1:
    names.remove('Anano')
print("ganaxlebuli sia", names)

print()
print("--------------------")
print()


# DAVALEBA N4
print("DAVALEBA N4")
print()

numbers = [10, 20, 30, 40, 50]
total_sum = 0
while len(numbers) > 2:
    removed = numbers.pop()
    total_sum += removed
print("darchenili sia: ", numbers)
print("migebuli jami: ", total_sum)

print()
print("--------------------")
print()


# DAVALEBA N5
print("DAVALEBA N5")
print()

class_a_grades = [85, 92, 78, 64]
class_b_grades = [99, 81, 73, 90]
class_a_grades.extend(class_b_grades)
class_a_grades.sort(reverse=True)

print("gaertianebulo da klebadobit dalagebuli nishnebi: ")
print(class_a_grades)

print()
print("--------------------")
print()

# DAVALEBA N6
print("DAVALEBA N6")
print()

elements = ['A', 'B', 'C', 'D']
original_length = len(elements)
for i in range(original_length):
    insert_index = (i * 2) + 1
    elements.insert(insert_index, '-')

print("shedegi :", elements)

print()
print("--------------------")
print()

# DAVALEBA N7
print("DAVALEBA N7")
print()

current_orders = [101, 102, 103]
archive_orders = current_orders.copy()
if len(archive_orders) > 0:
    print("asli warmatebit sheiqmna. arqivirebuli shekvetebi:", archive_orders)
    current_orders.clear()
    print("originali sia warmatebit gasuftavda.")

print("--- saboloo status ---")
print("current_orders (original):", current_orders)
print("archive_orders (asli):", archive_orders)

print()
print("--------------------")
print()

# DAVALEBA N8
print("DAVALEBA N8")
print()

word_list = ['r', 'a', 'd', 'a', 'r']
reversed_list = word_list.copy()
reversed_list.reverse()
if word_list == reversed_list:
    print("sityva palindromia")
else:
    print("sityva ar aris palindromi")

print()
print("--------------------")
print()

# DAVALEBA N9
print("DAVALEBA N9")
print()

numbers = [5, 15, 25]
while len(numbers) < 7:
    next_number = numbers[-1] + 10
    numbers.append(next_number)

print(numbers)

print()
print("--------------------")
print()

# DAVALEBA N10
print("DAVALEBA N10")
print()

fruits = ["apple", "banana", "cherry", "kiwi", "mango", "lemon"]
for fruit in fruits.copy():
    if 'a' in fruit:
        fruits.remove(fruit)

print(fruits)


print()
print()
print("___D_A_S_A_S_R_U_L_I___")