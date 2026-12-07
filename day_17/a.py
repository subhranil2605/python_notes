class int:
    def __int__(self, value):
        self.value = value

    def __str__(self):
        return f"{self.value}"


a = 45654
print(type(a))

b = str(a)
print(type(b))