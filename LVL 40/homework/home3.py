words = ["Python", "AI", "Development", "Code", "Learning", "Data"]

print("საწყისი სიტყვების სია:", words)

long = []

for word in words:
    word_length = len(word)
    
    if word_length > 4:
        long.append(word)

print("სიტყვები, რომელთა სიგრძე 4-ზე მეტია:", long)