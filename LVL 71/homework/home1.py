class Admin:
    def __init__(self, username, email):
        self.username = username
        self.email = email

class User(Admin):
    def __init__(self, username, email, password):
        super().__init__(username, email)
        self.password = password