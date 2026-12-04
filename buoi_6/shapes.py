from abc import ABC, abstractmethod
import math

class Shape(ABC):
    def __init__(self, size):
        if (size <= 0):
            raise ValueError("Size phai lon hon 0")
        self._size = size

    @property
    def size(self):
        return self._size

    @abstractmethod
    def area(self):
        pass

class Square(Shape):
    def __init__(self, side):
        super().__init__(side)

    def area(self):
        return self.size * self.size


class Circle(Shape):
    def __init__(self, radius):
        super().__init__(radius)

    def area(self):
        return self.size * self.size * math.pi

def total_area(shapes):
    sum = 0
    for i in shapes:
        sum += i.area()
    return sum

shapes = [Square(3), Circle(2)]
print(f"{total_area(shapes):.2f}")
print(total_area([]))
