class Dog:
    def __init__(self, breed="Doberman"):
        self.breed = breed


d1 = Dog()
d2 = Dog()
d3 = Dog()

print(d1.__dict__)
print(d2.__dict__)
print(d3.__dict__)
print("------------")

d1.name = "Luna"
d2.color = "Red"
d3.age = 2

print(d1.__dict__)
print(d2.__dict__)
print(d3.__dict__)
