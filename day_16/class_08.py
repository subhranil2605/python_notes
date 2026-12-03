# Methods that return values
# Methods that call methods


class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def is_square(self):
        return self.width == self.height

    def describe(self):
        if self.is_square():
            kind = "square"
        else:
            kind = "rectangle"
        return f"{kind} with area {self.area()}"


r = Rectangle(4, 4)
print(r.width)
print(r.height)

# # calculate the area
# area = r.area()
# print(area)

# is_square = r.is_square()
# print(is_square)

print(r.describe())
