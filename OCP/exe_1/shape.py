from abc import ABC, abstractmethod

class Shape(ABC):
    def __init__(self ,shape_type):
        self.shape_type = shape_type

    @abstractmethod
    def area(self):
        pass

