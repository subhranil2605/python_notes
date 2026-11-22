# Version 1: a plain function that is handed the data
# account = {
#     "owner": "Rutuja",
#     "balance": 7_00_00_00_0,  # because she went to KBC!
# }


# def withdraw(acc, amount):
#     if amount > acc["balance"]:
#         raise ValueError("Not possible")

#     acc["balance"] -= amount


# print(account)

# # withdraw 5000 rupees
# withdraw(account, 500)

# print(account)

# Version 2: the action lives with the data


class Account:
    def __init__(self, balance):
        self.balance = balance

    def withdraw(self, amount):
        if amount > self.balance:
            raise ValueError("Not possible")
        self.balance -= amount

    def deposit(self, amount):
        self.balance += amount

acc = Account(5000)
print(acc.balance)
acc.deposit(70000000)
print(acc.balance)
acc.withdraw(5000)
print(acc.balance)

