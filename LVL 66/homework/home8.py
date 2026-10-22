class Bank:
    def __init__(self, account_name, balance):
        self._account_name = account_name
        self.__balance = balance
        
    def get_account_name(self):
        return self._account_name

my_bank = Bank("საბანკო ანგარიში", 15000)

print(my_bank.get_account_name())
print(my_bank._Bank__balance)