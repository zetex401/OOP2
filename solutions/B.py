class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def move(self, dx, dy):
        self.x += dx
        self.y += dy

    def length(self, other):
        dx = other.x - self.x
        dy = other.y - self.y
        return round((dx * dx + dy * dy) ** 0.5, 2)
