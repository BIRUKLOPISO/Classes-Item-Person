class Person:
    def __init__(self, name, age, height):
        self.name = name
        self.age = age
        self.height = height

    def about_me(self):
        return f"Hello, I'm {self.name}. I'm {self.age} years old and {self.height} tall."


person1 = Person("Biruk", "26", "1.78")
person2 = Person("Am", "24", "1.7")

print(person1.about_me())
print(person2.about_me())
print(person2.name)
