# blueprint - an empty class
class BankAccount:
    """A simple bank account"""


rutuja = BankAccount()
rutuja.owner = "Rutuja Deshmukh"
rutuja.balance = 5000

subhranil = BankAccount()
subhranil.owner = "Subhranil Sarkar"

print(rutuja.owner, rutuja.balance)
print(subhranil.owner)

print(hasattr(subhranil, "balance"))
print(hasattr(rutuja, "balance"))
