class BankAccount:
    """A simple bank account"""

    # class attributes
    bank_name = "Rutuja's Bank"
    interest_rate = 0.02  # 2% per year
    total_accounts = 0

    def __init__(self, owner: str, balance: float = 0):
        self.owner = owner
        self.balance = balance

        self.history: list[str] = []

        BankAccount.total_accounts += 1

    def deposit(self, amount: float) -> bool:
        if amount <= 0:
            return False
        self.balance += amount
        self.history.append(f"deposit {amount}")
        return True

    def withdraw(self, amount) -> bool:
        if amount <= 0 or amount > self.balance:
            return False

        self.balance -= amount
        self.history.append(f"withdraw {amount}")
        return True

    def add_interest(self):
        interest = round(self.balance * self.interest_rate, 2)
        self.deposit(interest)
        self.history.append(f"interest {interest}")

    def __str__(self):
        return f"{self.owner}: ₹{self.balance:.2f}"


rutuja = BankAccount("Rutuja", 450)
subhranil = BankAccount("Subhranil", 781)

print(rutuja)  # owner: ₹balance -> 2 decimals
print(subhranil)  # owner: ₹balance -> 2 decimals


rutuja.deposit(100)
rutuja.withdraw(50)
rutuja.withdraw(10000)

print(rutuja.history)
print(subhranil.history)

print("Accounts opened:", BankAccount.total_accounts)