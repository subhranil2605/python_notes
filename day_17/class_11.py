class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __str__(self):
        return f"name is {self.name} and age is {self.age}"


for i in range(5):
    d = Dog(name=f"'Dog {i}'", age=i + 1)
    print(d) # print(str(d))


# 1. how python knows to print this: "<__main__.Dog object at 0x000001F8FE0A6F90>"
# 2. how can we change it?
