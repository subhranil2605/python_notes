class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __repr__(self):
        return f"name is {self.name} and age is {self.age}"


d = Dog("Max", 4)
print(d) # print(repr(d))
