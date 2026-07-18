# --- მეთოდები, რომლებიც ხელმისაწვდომი არ არის Tuple-ებისთვის ---

# my_tuple.append(x)     # ვერ დაამატებთ ახალ ელემენტს ბოლოში
# my_tuple.extend(list)  # ვერ გააერთიანებთ სხვა სიას კორტეჟთან
# my_tuple.insert(i, x)  # ვერ ჩასვამთ ელემენტს კონკრეტულ პოზიციაზე
# my_tuple.remove(x)     # ვერ წაშლით კონკრეტულ ელემენტს მნიშვნელობის მიხედვით
# my_tuple.pop(i)        # ვერ ამოიღებთ ელემენტს ინდექსის მიხედვით
# my_tuple.clear()       # ვერ გაასუფთავებთ კორტეჟს (მისი დაცლა შეუძლებელია)
# my_tuple.sort()        # ვერ დაალაგებთ კორტეჟს პირდაპირ (ადგილზე/in-place)
# my_tuple.reverse()     # ვერ შეატრიალებთ კორტეჟს პირდაპირ (ადგილზე/in-place)

# --- გარდა ამისა, შეუძლებელია პირდაპირი ცვლილება (Assignment) ---

# my_tuple[0] = 100      # TypeError: 'tuple' object does not support item assignment
# del my_tuple[0]        # TypeError: 'tuple' object doesn't support item deletion