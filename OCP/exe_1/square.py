from OCP.exe_1.shape import Shape

class Square(Shape):
    def __init__(self ,name ,side_a):
        super(). __init__(name)
        self.side_a = side_a

    def area(self):
        return self.side_a * 2