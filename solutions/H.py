class Cell:
    def __init__(self, state):
        self._state = state

    def status(self):
        return self._state


class Checkers:
    def __init__(self):
        self.board = {}
        for row in range(1, 9):
            for column, letter in enumerate("ABCDEFGH", start=1):
                state = "X"
                if (row + column) % 2 == 0:
                    if row <= 3:
                        state = "W"
                    elif row >= 6:
                        state = "B"
                self.board[letter + str(row)] = Cell(state)

    def get_cell(self, p):
        return self.board[p]

    def move(self, f, t):
        self.board[t] = self.board[f]
        self.board[f] = Cell("X")
