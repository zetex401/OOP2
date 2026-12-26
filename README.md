# ООП 2. Классы и методы в Python

**Арсений Мухитов** · Программная инженерия, 2 курс  
КазНУ имени аль-Фараби

В каждой задаче есть пример с ответом. Полный код можно раскрыть под примером или открыть в [папке с решениями](solutions/).

## A. Классная точка

Создать точку и вывести её координаты.

```python
point = Point(3, 5)
print(point.x, point.y)
```

**Результат**

```text
3 5
```

При создании точки я сохраняю координаты в двух полях, `x` и `y`.

<details>
<summary>Показать решение</summary>

```python
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y
```

[Открыть A.py](solutions/A.py)

</details>

## B. Классная точка 2.0

Переместить точку и найти расстояние до другой точки.

```python
a = Point(1, 1)
b = Point(0, 0)
a.move(2, 3)
print(a.x, a.y)
print(a.length(b))
```

**Результат**

```text
3 4
5.0
```

После переноса точка оказалась в (3, 4). Расстояние до начала координат равно 5 по теореме Пифагора.

<details>
<summary>Показать решение</summary>

```python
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
```

[Открыть B.py](solutions/B.py)

</details>

## C. Не нажимай красную кнопку!

При каждом нажатии выводить «Тревога!» и считать нажатия.

```python
first = RedButton()
second = RedButton()
first.click()
first.click()
print(first.count(), second.count())
```

**Результат**

```text
Тревога!
Тревога!
2 0
```

У каждой кнопки свой счётчик. Первую нажали два раза, а вторую ни разу.

<details>
<summary>Показать решение</summary>

```python
class RedButton:
    def __init__(self):
        self._clicks = 0

    def click(self):
        self._clicks += 1
        print("Тревога!")

    def count(self):
        return self._clicks
```

[Открыть C.py](solutions/C.py)

</details>

## D. Работа не волк

Посчитать, сколько часов отработал программист и сколько он заработал с учётом повышения.

```python
worker = Programmer("Иван", "Junior")
worker.work(2)
worker.rise()
worker.work(3)
print(worker.info())
```

**Результат**

```text
Иван 5ч. 65тгр.
```

Первые два часа оплачиваются по 10 тугриков, следующие три по 15. Всего получается 2 × 10 + 3 × 15 = 65 тугриков.

<details>
<summary>Показать решение</summary>

```python
class Programmer:
    def __init__(self, name, position):
        self.name = name
        self.hours = 0
        self.salary = 0
        self.rate = {"Junior": 10, "Middle": 15, "Senior": 20}[position]

    def work(self, time):
        self.hours += time
        self.salary += self.rate * time

    def rise(self):
        self.rate += 5 if self.rate < 20 else 1

    def info(self):
        return f"{self.name} {self.hours}ч. {self.salary}тгр."
```

[Открыть D.py](solutions/D.py)

</details>

## E. Классный прямоугольник

Найти периметр и площадь по двум противоположным углам.

```python
rect = Rectangle((1, 1), (5, 4))
print(rect.perimeter())
print(rect.area())
```

**Результат**

```text
14
12
```

Ширина равна 4, высота равна 3. Для периметра я удвоил сумму сторон, а для площади перемножил их.

<details>
<summary>Показать решение</summary>

```python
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
```

[Открыть E.py](solutions/E.py)

</details>

## F. Классный прямоугольник 2.0

Переместить прямоугольник и изменить его размеры.

```python
rect = Rectangle((1, 1), (5, 4))
rect.move(2, -1)
print(rect.get_pos(), rect.get_size())
rect.resize(6, 2)
print(rect.get_pos(), rect.get_size())
```

**Результат**

```text
(3, 3) (4, 3)
(3, 3) (6, 2)
```

После переноса верхний левый угол оказался в (3, 3). Метод `resize` изменил ширину и высоту, а угол остался на месте.

<details>
<summary>Показать решение</summary>

```python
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
```

[Открыть F.py](solutions/F.py)

</details>

## G. Классный прямоугольник 3.0

Повернуть прямоугольник на 90° и увеличить его вдвое, сохранив центр.

```python
rect = Rectangle((0, 0), (4, 2))
rect.turn()
print(rect.get_pos(), rect.get_size())
rect.scale(2)
print(rect.get_pos(), rect.get_size())
```

**Результат**

```text
(1.0, 3.0) (2, 4)
(0.0, 5.0) (4, 8)
```

При повороте ширина и высота меняются местами. После увеличения обе стороны становятся вдвое длиннее. Центр остаётся в точке (2, 1). Дробные размеры я округляю до сотых.

<details>
<summary>Показать решение</summary>

```python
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
```

[Открыть G.py](solutions/G.py)

</details>

## H. Шашки

Расставить шашки на доске и показать, как меняются клетки после хода.

```python
board = Checkers()
print(board.get_cell("C3").status(), board.get_cell("D4").status())
board.move("C3", "D4")
print(board.get_cell("C3").status(), board.get_cell("D4").status())
```

**Результат**

```text
W X
X W
```

Белая шашка перешла с C3 на D4. Буква `W` означает белую шашку, `B` — чёрную, `X` — пустую клетку.

<details>
<summary>Показать решение</summary>

```python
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
```

[Открыть H.py](solutions/H.py)

</details>

## I. Очередь

Добавить три числа и извлечь их в порядке добавления.

```python
queue = Queue()
for number in [1, 2, 3]:
    queue.push(number)
print(queue.pop(), queue.pop(), queue.pop())
print(queue.is_empty())
```

**Результат**

```text
1 2 3
True
```

Как в очереди в магазине, первым выходит тот, кто пришёл первым. Для этого я добавляю элементы справа и забираю слева.

<details>
<summary>Показать решение</summary>

```python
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
```

[Открыть I.py](solutions/I.py)

</details>

## J. Стек

Добавить те же три числа и извлечь их в обратном порядке.

```python
stack = Stack()
for number in [1, 2, 3]:
    stack.push(number)
print(stack.pop(), stack.pop(), stack.pop())
print(stack.is_empty())
```

**Результат**

```text
3 2 1
True
```

Стек похож на стопку тарелок. Последней положили тройку, поэтому её и сняли первой. После трёх вызовов `pop` стек пуст.

<details>
<summary>Показать решение</summary>

```python
class Stack:
    def __init__(self):
        self._items = []

    def push(self, item):
        self._items.append(item)

    def pop(self):
        return self._items.pop()

    def is_empty(self):
        return not self._items
```

[Открыть J.py](solutions/J.py)

</details>

## Проверка

Из папки `oop2` можно запустить [демонстрацию](demo.py) и [тесты](test_oop.py).

```bash
python3 demo.py
python3 test_oop.py
```

[Результаты проверки](results.txt) · [Тема 5.1 в учебнике Яндекса](https://contest.yandex.ru/tracks/python/object-oriented-programming/python-object-model-classes-fields-methods) · [Условия задач](https://github.com/andreypomortsev/yndx-python-handbook/tree/main/problems/russian/5.1)
