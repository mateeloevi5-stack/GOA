
user_data = {
    "name": "გიორგი",
    "age": 25,
    "email": "giorgi@example.com"
}

try:
    print(user_data["phone"])

except KeyError:
    print("შეცდომა: ასეთი გასაღები (Key) ლექსიკონში არ არსებობს.")