class Dog:
    # constructor method
    def __init__(self, name, age=1, breed="mixed"):
        self.name = name
        self.age = age
        self.breed = breed

    def bark(self):
        print("bark() has been called")


a = Dog(name="Rex")
print(a.name, a.age, a.breed)


# b = Dog(name="Luna", age=5, breed="doberman")
# print(b.name, b.age, b.breed)
