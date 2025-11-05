from OCP.exe_1.shape import Shape
class Rectangle(Shape):
    def __init__(self ,name ,side_a ,side_b):
        super().__init__(name)
        self.side_a = side_a
        self.side_b = side_b

    def area(self):
        return self.side_a * self.side_b