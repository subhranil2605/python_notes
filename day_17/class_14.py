# Encapsulation: protecting an object's data


class Account:
    def __init__(self, balance: float):
        self._balance = balance # private attribute

    def deposit(self, amount):
        


acct = Account(100)
print(acct._balance)
acct._balance -= 500
print(acct._balance)
