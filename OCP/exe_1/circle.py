from OCP.exe_1.shape import Shape
from math import pi
class Circle(Shape):
    def __init(self  ,name,radius):
        super().__init__(name)
        self.radius = radius

    def area(self):
        return pi * self.radius **2
