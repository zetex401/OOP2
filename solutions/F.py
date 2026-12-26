class Rectangle:
    def __init__(self, first, second):
        x1, y1 = first
        x2, y2 = second
        self.left = min(x1, x2)
        self.top = max(y1, y2)
        self.width = abs(x2 - x1)
        self.height = abs(y2 - y1)

    def perimeter(self):
        return round(2 * (self.width + self.height), 2)

    def area(self):
        return round(self.width * self.height, 2)

    def get_pos(self):
        return round(self.left, 2), round(self.top, 2)

    def get_size(self):
        return round(self.width, 2), round(self.height, 2)

    def move(self, dx, dy):
        self.left += dx
        self.top += dy

    def resize(self, width, height):
        self.width = width
        self.height = height
