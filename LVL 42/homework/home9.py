def check_password(password):
    try:
        if len(password) < 8:
            raise ValueError("Password too short")
        if " " in password:
            raise ValueError("Password cannot contain spaces")
        
        return "Password accepted"
        
    except ValueError as e:
        return str(e)

print(check_password("12345"))
print(check_password("mypassword"))
print(check_password("12341234"))