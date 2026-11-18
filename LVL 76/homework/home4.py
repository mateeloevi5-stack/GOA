def analyze_list(lst):
    match lst:
        case []:
            return "სია ცარიელია"
        case [x]:
            return f"სია შეიცავს 1 ელემენტს: {x}"
        case [x, y]:
            return f"სია შეიცავს 2 ელემენტს: {x} და {y}"
        case [x, y, *rest]:
            return f"შეიცავს მინიმუმ 2 ელემენტს, დანარჩენი: {rest}"

print(analyze_list([10, 20, 30, 40]))

def analyze_list(lst):
    match lst:
        case[]