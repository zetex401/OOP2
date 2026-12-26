class Queue:
    def __init__(self):
        from collections import deque

        self._items = deque()

    def push(self, item):
        self._items.append(item)

    def pop(self):
        return self._items.popleft()

    def is_empty(self):
        return not self._items
