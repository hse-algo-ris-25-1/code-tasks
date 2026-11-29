import unittest

from doubly_linked_list import DoublyLinkedList


class TestDoublyLinkedList(unittest.TestCase):
    """Набор тестов для класса DoublyLinkedList."""

    def test_empty_init(self):
        """Новый список пустой: длина 0, head и tail = None."""
        lst = DoublyLinkedList()
        self.assertEqual(len(lst), 0)
        self.assertIsNone(lst.head)
        self.assertIsNone(lst.tail)

    def test_append_one(self):
        """append добавляет один элемент в конец."""
        lst = DoublyLinkedList()
        lst.append(10)
        self.assertEqual(len(lst), 1)
        self.assertEqual(list(lst), [10])

    def test_append_many(self):
        """append несколько раз сохраняет порядок элементов."""
        lst = DoublyLinkedList()
        for val in [1, 2, 3]:
            lst.append(val)
        self.assertEqual(len(lst), 3)
        self.assertEqual(list(lst), [1, 2, 3])

    def test_insert_middle(self):
        """insert вставляет элемент в середину списка."""
        lst = DoublyLinkedList()
        for val in [1, 3]:
            lst.append(val)
        lst.insert(1, 2)
        self.assertEqual(list(lst), [1, 2, 3])

    def test_index_found(self):
        """index возвращает индекс первого найденного элемента."""
        lst = DoublyLinkedList()
        for val in ["a", "b", "c"]:
            lst.append(val)
        self.assertEqual(lst.index("b"), 1)

    def test_iteration(self):
        """Итерация по списку возвращает значения от головы к хвосту."""
        lst = DoublyLinkedList()
        for val in [1, 2, 3]:
            lst.append(val)
        self.assertEqual([x for x in lst], [1, 2, 3])

    def test_reversed(self):
        """Обратный обход возвращает значения от хвоста к голове."""
        lst = DoublyLinkedList()
        for val in [1, 2, 3]:
            lst.append(val)
        self.assertEqual([x for x in reversed(lst)], [3, 2, 1])

    """ Дополнительные тесты """
    """проверка что индекс вне заданного диапазона даёт ошибку"""

    def test_insert_invalid_index(self):
        lst = DoublyLinkedList()
        lst.append(1)
        with self.assertRaises(IndexError):
            lst.insert(-1, 5)
        with self.assertRaises(IndexError):
            lst.insert(2, 5)

    """ проверка что удаление головы и хвоста корректно обновляет head/tail"""

    def test_remove_head_and_tail(self):
        lst = DoublyLinkedList()
        for val in [1, 2, 3]:
            lst.append(val)
        lst.remove(1)
        lst.remove(3)
        self.assertEqual(list(lst), [2])
        self.assertIs(lst.head, lst.tail)
        self.assertIsNone(lst.head.prev)
        self.assertIsNone(lst.head.next)

    """проверка что remove удаляет только первое вхождение"""

    def test_remove_first_occurrence_only(self):
        lst = DoublyLinkedList()
        for val in [1, 2, 1, 3]:
            lst.append(val)
        lst.remove(1)
        self.assertEqual(list(lst), [2, 1, 3])

    """проверка что удаление отсутствующего значения даёт ошибку"""

    def test_remove_missing_raises(self):

        lst = DoublyLinkedList()
        lst.append(1)
        with self.assertRaises(ValueError):
            lst.remove(99)

    """проверка что индекс отсутствующего значения возвращает None, а не исключение"""

    def test_index_missing_returns_none(self):
        lst = DoublyLinkedList()
        for val in [1, 2, 3]:
            lst.append(val)
        self.assertIsNone(lst.index(99))


if __name__ == "__main__":
    unittest.main()
