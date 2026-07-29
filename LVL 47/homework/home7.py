filter = lambda strings: [s for s in strings if len(s) > 5]

words_list = ["ვაშლი", "მანქანა", "კალამი", "კომპიუტერი", "სახლი"]
print(filter(words_list))