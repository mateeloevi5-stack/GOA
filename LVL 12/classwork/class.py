
text1 = "hello world"
print(text1.upper())
text2 = "Python 2026"
print(text2.upper())
text3 = "პითონი"
print(text3.upper())

print()
print()

text1 = "GEORGIA"
print(text1.lower())
text2 = "Code_CAMP"
print(text2.lower())
text3 = "HTML & CSS"
print(text3.lower())

print()
print()

text1 = "welcome to python."
print(text1.capitalize())
text2 = "LEARN PYTHON"
print(text2.capitalize()) 
text3 = "hello"
print(text3.capitalize())

print()
print()

text1 = "programming"
print(text1.title())
text2 = "hello, welcome back!"
print(text2.title())
text3 = "data science 101"
print(text3.title())

print()
print()

text = "I love programming"
print(text.find("love"))
text = "Apple, Banana, Cherry"
print(text.find("a"))
text = "Hello World"
print(text.find("Python"))

print()
print()

text = "Python is fun"
print(text.index("is"))
text = "Frontend"
print(text.index("e"))
text = "Backend"

print()
print()

text = "banana"
print(text.count("a")) 
text = "cisferi ca da shavi zgva"
print(text.count("cisferi"))
text = "Hello World"
print(text.count("xyz"))

print()
print()

text = "nika"
print(text.startswith("mate"))
text = "Python Developer"
print(text.startswith("python"))
text = "123139135"
print(text.startswith("139"))

print()
print()

filename = "document.pdf"
print(filename.endswith(".pdf"))
email = "user@gmail.com"
print(email.endswith(".org"))
text = "The end."
print(text.endswith("."))

print()
print()

text = "Python"
print(text.isalpha())
text = "Python3"
print(text.isalpha())
text = "Hello World"
print(text.isalpha())

print()
print()

text = "12345"
print(text.isdigit())
text = "123.45"
print(text.isdigit())
text = "nomeri"
print(text.isdigit()) 

print()
print()

text = "User123"
print(text.isalnum())
text = "Python_3"
print(text.isalnum())
text = "100%"
print(text.isalnum()) 

print()
print()

text = "I like apples"
print(text.replace("apples", "oranges"))
text = "2024-2025-2026"
print(text.replace("-", "/"))
text = "gamarjoba megobaro"
print(text.replace(" ", ""))

print()
print()

text = "vashli msxali atami"
print(text.split())
text = "html,css,javascript"
print(text.split(","))
text = "2026/05/15"
print(text.split("/")) 

print()
print()

words = ['Python', 'is', 'awesome']
print(" ".join(words)) 
date_parts = ['15', '05', '2026']
print("-".join(date_parts))
letters = ['G', 'E', 'O']
print("".join(letters)) 

print()
print()

text = "   hello   "
print(text.strip())
text = "---important---"
print(text.strip("-"))
text = "\nPython\t"
print(text.strip())