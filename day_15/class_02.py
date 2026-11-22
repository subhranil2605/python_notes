# dog1_name, dog1_age = "Rex", 3
# dog2_name, dog2_age = "Luna", 5
# dog3_name, dog3_age = "Max", 2

# print(f"{dog1_name} is {dog1_age}")

# 3 dogs = 6 variables. 100 dogs = 200 variables

# A dog is a thing that has a name and an age.

# blueprint for the Dog
class Dog:
    pass


# create objects
d1 = Dog()
d2 = Dog()
d3 = Dog()

# attach data to One object with the dot
d1.name = "Rex"
d2.name = "Luna"

print(d1.name)
print(d2.name)

print(type(d1))
print(isinstance(d1, Dog))


a = "5"

if isinstance(a, int):
    b = a * 100
elif isinstance(a, str):
    print("multiplication on string not possible")

# isinstance(object, class) -> check the `object` is from the `class`