#  დაწერეთ მოცემული პროგრამა match case-ით. მოცემული გაქვთ ცვლადი month, რომელშიც შეინახავთ რომელიმე თვეს. 
# თქვენი დავალებაა შეამოწმოთ month ცვლადი და მის მიხედვით დააბრუნოთ რომელი სეზონია (spring, summer, fall, winter). 
# გამოიყენეთ დღეს ნასწავლი მასალა.

month = "july"

match month:
    case "december" | "january" | "february":
        season = "winter"
    case "march" | "april" | "may":
        season = "spring"
    case "june" | "july" | "august":
        season = "summer"
    case "september" | "october" | "november":
        season = "fall"
    case _:
        season = "wrong month"
print(f"season - {season}")