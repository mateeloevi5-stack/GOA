is_palindrome = lambda text: (
    cleaned := "".join(text.lower().split()),
    cleaned == cleaned[::-1]
)[1]

print(is_palindrome("ანა"))
print(is_palindrome("მანქანა"))
print(is_palindrome("აი ია"))