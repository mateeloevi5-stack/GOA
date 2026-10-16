class User:
    def __init__(self, username, email):
        self.username = username
        self.email = email


class Admin(User):
    def __init__(self, username, email, role):
        super().__init__(username, email)
        self.role = role


a = Admin("admin1", "admin@example.com", "superadmin")
print(a.username, a.email, a.role)