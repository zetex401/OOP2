class Rectangle:
    def __init__(self, first, second):
        x1, y1 = first
        x2, y2 = second
        self.left = min(x1, x2)
        self.top = max(y1, y2)
        self.resize(abs(x2 - x1), abs(y2 - y1))

    def perimeter(self):
        return round(2 * (self.width + self.height), 2)

    def area(self):
        return round(self.width * self.height, 2)

    def get_pos(self):
        return round(self.left, 2), round(self.top, 2)

    def get_size(self):
        return self.width, self.height

    def move(self, dx, dy):
        self.left += dx
        self.top += dy

    def resize(self, width, height):
        self.width = round(width, 2)
        self.height = round(height, 2)

    def _resize_around_center(self, width, height):
        # Центр может лежать между сотыми. Сохраняем его без округления.
        center_x = self.left + self.width / 2
        center_y = self.top - self.height / 2
        self.resize(width, height)
        self.left = center_x - self.width / 2
        self.top = center_y + self.height / 2

    def turn(self):
        self._resize_around_center(self.height, self.width)

    def scale(self, factor):
        self._resize_around_center(self.width * factor, self.height * factor)
