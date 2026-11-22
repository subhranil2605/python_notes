# constructor
# __init__ and self


# def generate_dog(name, age):
#     return {"name": name, "age": age}


# d = generate_dog("Luna", 5)
# print(d)


class Dog:
    # constructor method
    def __init__(self, name, age):
        self.name = name
        self.age = age


rex = Dog("Rex", 3)
luna = Dog("Luna", 5)

print(rex.name, rex.age)
print(luna.name, luna.age)
