import math


class Shape:
    def area(self):
        raise NotImplementedError("Subclass must implement this method")



class Rectangle(Shape):
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width



class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius * self.radius



shapes = [
    Rectangle(10, 5),
    Circle(7)
]

for shape in shapes:
    print(f"{shape.__class__.__name__} Area: {shape.area():.2f}")

