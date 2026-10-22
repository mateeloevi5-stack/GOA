class UserInfo:
    def __init__(self, name, surname, age, address):
        self.name = name
        self.surname = surname
        self._age = age
        self._address = address
        
    def get_contact_info(self):
        return f"{self._age}, {self._address}"

user = UserInfo("ლუკა", "მეგრელიშვილი", 25, "ქუთაისი")

print(user._age, user._address)
print(user.get_contact_info())