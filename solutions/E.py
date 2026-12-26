class Rectangle:
    def __init__(self, first, second):
        x1, y1 = first
        x2, y2 = second
        self.width = abs(x2 - x1)
        self.height = abs(y2 - y1)

    def perimeter(self):
        return round(2 * (self.width + self.height), 2)

    def area(self):
        return round(self.width * self.height, 2)
