import io
import unittest
from contextlib import redirect_stdout

from solutions import A, B, C, D, E, F, G, H, I, J


class TestOOP(unittest.TestCase):
    def test_A_coordinates(self):
        p = A.Point(3, 5)
        self.assertEqual((p.x, p.y), (3, 5))

    def test_A_two_points(self):
        first = A.Point(-1, 2.5)
        second = A.Point(0, 0)
        second.y = 4
        self.assertEqual(first.y, 2.5)

    def test_B_distance(self):
        a, b = B.Point(2, -7), B.Point(7, 9)
        self.assertEqual(a.length(b), 16.76)
        self.assertEqual(b.length(a), 16.76)
        self.assertEqual(a.length(a), 0)

    def test_B_move(self):
        p = B.Point(-1, 6)
        p.move(4, -2)
        self.assertEqual((p.x, p.y), (3, 4))
        self.assertEqual(p.length(B.Point(0, 0)), 5)

    def test_C_independent_buttons(self):
        a, b = C.RedButton(), C.RedButton()
        self.assertEqual(a.count(), 0)
        output = io.StringIO()
        with redirect_stdout(output):
            for button in [b, a, b, a, b]:
                button.click()
        self.assertEqual(output.getvalue(), "Тревога!\n" * 5)
        self.assertEqual((a.count(), b.count()), (2, 3))

    def test_D_promotion_history(self):
        worker = D.Programmer("Васильев Иван", "Junior")
        for shift, hours, total in [(750, 750, 7500), (500, 1250, 15000),
                                    (250, 1500, 20000), (250, 1750, 25250)]:
            worker.work(shift)
            self.assertEqual(worker.info(), f"Васильев Иван {hours}ч. {total}тгр.")
            worker.rise()

    def test_D_middle_and_senior(self):
        m = D.Programmer("А", "Middle")
        self.assertEqual(m.info(), "А 0ч. 0тгр.")
        m.work(2)
        m.rise()
        m.work(1)
        self.assertEqual(m.info(), "А 3ч. 50тгр.")
        s = D.Programmer("Б", "Senior")
        s.rise()
        s.rise()
        s.work(2)
        self.assertEqual(s.info(), "Б 2ч. 44тгр.")

    def test_E_diagonals(self):
        for x1, x2 in [(3.2, 7.52), (7.52, 3.2)]:
            for y1, y2 in [(-4.3, 3.14), (3.14, -4.3)]:
                r = E.Rectangle((x1, y1), (x2, y2))
                self.assertEqual(r.area(), 32.14)
                self.assertEqual(r.perimeter(), 23.52)

    def test_E_rounding(self):
        r = E.Rectangle((0, 0), (2.333, 3))
        self.assertEqual(r.area(), 7.0)
        self.assertEqual(r.perimeter(), 10.67)

    def test_F_position(self):
        r = F.Rectangle((3.2, -4.3), (7.52, 3.14))
        self.assertEqual(r.get_pos(), (3.2, 3.14))
        r.move(1.32, -5)
        self.assertEqual(r.get_pos(), (4.52, -1.86))
        self.assertEqual(r.get_size(), (4.32, 7.44))

    def test_F_resize(self):
        r = F.Rectangle((4, 2), (-2, 6))
        r.resize(2.5, 4)
        self.assertEqual(r.get_pos(), (-2, 6))
        self.assertEqual(r.get_size(), (2.5, 4))
        self.assertEqual((r.area(), r.perimeter()), (10, 13))

    def test_G_examples(self):
        a = G.Rectangle((3.14, 2.71), (-3.14, -2.71))
        a.turn()
        self.assertEqual(a.get_pos(), (-2.71, 3.14))
        self.assertEqual(a.get_size(), (5.42, 6.28))
        b = G.Rectangle((3.14, 2.71), (-3.14, -2.71))
        b.scale(2)
        self.assertEqual(b.get_pos(), (-6.28, 5.42))
        self.assertEqual(b.get_size(), (12.56, 10.84))

    def test_G_shifted_center(self):
        r = G.Rectangle((2, 3), (8, 5))
        r.turn()
        self.assertEqual(r.get_pos(), (4, 7))
        self.assertEqual(r.get_size(), (2, 6))
        r.scale(0.5)
        self.assertEqual(r.get_pos(), (4.5, 5.5))
        self.assertEqual(r.area(), 3)
        r.move(-1, 1)
        r.resize(4, 6)
        self.assertEqual(r.get_pos(), (3.5, 6.5))
        self.assertEqual(r.perimeter(), 20)

    def test_G_fractional_scale(self):
        rect = G.Rectangle((0, 0), (1.12, 2))
        rect.scale(1.12)
        self.assertEqual(rect.get_size(), (1.25, 2.24))
        self.assertEqual(rect.area(), 2.8)
        self.assertEqual(rect.perimeter(), 6.98)
        rect.scale(2)
        self.assertEqual(rect.get_size(), (2.5, 4.48))
        self.assertEqual(rect.get_pos(), (-0.69, 3.24))

    def test_G_no_drift(self):
        rect = G.Rectangle((1.1, 0), (2.35, 2.24))
        original = rect.get_pos(), rect.get_size()
        for _ in range(4):
            rect.turn()
        self.assertEqual((rect.get_pos(), rect.get_size()), original)
        rect.scale(1)
        self.assertEqual((rect.get_pos(), rect.get_size()), original)

    def test_G_resize_then_scale(self):
        rect = G.Rectangle((0, 0), (1, 1))
        rect.resize(1.234, 2.346)
        self.assertEqual(rect.get_size(), (1.23, 2.35))
        rect.scale(3)
        self.assertEqual(rect.get_size(), (3.69, 7.05))

    def test_H_initial_board(self):
        board = H.Checkers()
        for row, expected in zip("87654321", [
            "XBXBXBXB", "BXBXBXBX", "XBXBXBXB", "XXXXXXXX",
            "XXXXXXXX", "WXWXWXWX", "XWXWXWXW", "WXWXWXWX",
        ]):
            actual = "".join(board.get_cell(c + row).status() for c in "ABCDEFGH")
            self.assertEqual(actual, expected)

    def test_H_moves(self):
        board = H.Checkers()
        board.move("C3", "D4")
        board.move("H6", "G5")
        for pos, state in [("C3", "X"), ("D4", "W"), ("H6", "X"), ("G5", "B")]:
            self.assertIsInstance(board.get_cell(pos), H.Cell)
            self.assertEqual(board.get_cell(pos).status(), state)
        self.assertEqual(H.Checkers().get_cell("C3").status(), "W")

    def test_I_fifo(self):
        queue = I.Queue()
        self.assertTrue(queue.is_empty())
        for i in range(10):
            queue.push(i)
        self.assertFalse(queue.is_empty())
        self.assertEqual([queue.pop() for _ in range(10)], list(range(10)))
        self.assertTrue(queue.is_empty())

    def test_J_lifo(self):
        stack = J.Stack()
        for i in range(10):
            stack.push(i)
        self.assertFalse(stack.is_empty())
        self.assertEqual([stack.pop() for _ in range(10)], list(reversed(range(10))))
        self.assertTrue(stack.is_empty())

    def test_I_J_interleaved(self):
        for cls, expected in [(I.Queue, [1, None, 3]), (J.Stack, [None, 3, 1])]:
            items = cls()
            items.push(1)
            items.push(None)
            first = items.pop()
            items.push(3)
            self.assertEqual([first, items.pop(), items.pop()], expected)
            self.assertTrue(items.is_empty())


if __name__ == "__main__":
    unittest.main(verbosity=2)
