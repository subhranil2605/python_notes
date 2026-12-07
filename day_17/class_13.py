class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __str__(self) -> str:  # friendly, for users
        return f"{self.name}, age {self.age}"

    def __repr__(self) -> str:  # exact, for developers
        return f"Dog({self.name!r}, {self.age!r})"


d = Dog("Max", 4)
print(d)
print(repr(d))

# Max, age 4
# Dog("Max", 4)
