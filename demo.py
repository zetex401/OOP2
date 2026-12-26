"""Примеры для запуска на защите. В Контест отправляется только файл задачи."""
from solutions import A, B, C, D, E, F, G, H, I, J


def main():
    point = A.Point(3, 5)
    print("A. Координаты:", point.x, point.y)

    p, q = B.Point(2, -7), B.Point(7, 9)
    print("B. Расстояние:", p.length(q))
    p.move(5, 16)
    print("После переноса:", p.length(q))

    print("C. Две кнопки")
    first, second = C.RedButton(), C.RedButton()
    for button in (second, first, second, first, second):
        button.click()
    print("Нажатия:", first.count(), second.count())

    print("D. Зарплата с учётом повышений")
    worker = D.Programmer("Васильев Иван", "Junior")
    worker.work(750)
    print(worker.info())
    for hours in (500, 250, 250):
        worker.rise()
        worker.work(hours)
        print(worker.info())

    r = E.Rectangle((3.2, -4.3), (7.52, 3.14))
    print("E. Периметр и площадь:", r.perimeter(), r.area())

    r = F.Rectangle((3.2, -4.3), (7.52, 3.14))
    print("F. До переноса:", r.get_pos(), r.get_size())
    r.move(1.32, -5)
    print("После переноса:", r.get_pos(), r.get_size())
    r.resize(4, 6)
    print("После изменения размера:", r.get_pos(), r.get_size())

    r = G.Rectangle((2, 3), (8, 5))
    print("G. Исходный прямоугольник:", r.get_pos(), r.get_size())
    r.turn()
    print("После поворота:", r.get_pos(), r.get_size())
    r.scale(0.5)
    print("После уменьшения вдвое:", r.get_pos(), r.get_size())

    print("H. Доска после ходов C3–D4 и H6–G5")
    board = H.Checkers()
    board.move("C3", "D4")
    board.move("H6", "G5")
    for row in "87654321":
        print(row, *[board.get_cell(c + row).status() for c in "ABCDEFGH"])
    print("  A B C D E F G H")

    for title, data in (("I. Очередь", I.Queue()), ("J. Стек", J.Stack())):
        for number in range(10):
            data.push(number)
        output = []
        while not data.is_empty():
            output.append(data.pop())
        print(title + ":", *output)


if __name__ == "__main__":
    main()
