#.split()
#გამოიყენება: სტრიქონის (ტექსტის) დაშლა მცირე ნაწილებად გარკვეული 
#გამყოფის (separator) მიხედვით. შედეგად გვიბრუნებს სიას (list).
#თუ გამყოფს არ მივუთითებთ, ავტომატურად ყოფს თეთრი სივრცეების (space, tab, newline) მიხედვით.

text = "გამარჯობა, როგორ ხარ?"
words = text.split(" ")
print(words)

data = "ვაშლი,მსხალი,ატამი"
fruit_list = data.split(",")
print(fruit_list)


#.join()
#გამოიყენება: სიის (list) ელემენტების გაერთიანება ერთ დიდ სტრიქონად.
#მეთოდს ვუძახებთ იმ სიმბოლოს, რომელიც უნდა ჩაისვას ელემენტებს შორის.

word_list = ["პითონი", "არის", "მარტივი"]
sentence = " ".join(word_list)
print(sentence)

date_parts = ["2026", "07", "03"]
formatted_date = "-".join(date_parts)
print(formatted_date)