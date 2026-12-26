class RedButton:
    def __init__(self):
        self._clicks = 0

    def click(self):
        self._clicks += 1
        print("Тревога!")

    def count(self):
        return self._clicks
