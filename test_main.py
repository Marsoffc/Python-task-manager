# test_main.py
import unittest
from unittest.mock import patch
from io import StringIO
import main


class TestAddTask(unittest.TestCase):
    """Тесты для функции add_task."""

    @patch("builtins.input", return_value="Купить молоко")
    def test_add_task_success(self, mock_input):
        """Корректное добавление задачи: проверка записи в словарь и сообщения."""
        tasks = {}
        with patch("sys.stdout", new_callable=StringIO) as mock_stdout:
            main.add_task(tasks)

        self.assertEqual(len(tasks), 1)
        self.assertIn(1, tasks)
        self.assertEqual(tasks[1]["title"], "Купить молоко")
        self.assertFalse(tasks[1]["done"])
        self.assertIn("Задача добавлена с номером 1", mock_stdout.getvalue())

    @patch("builtins.input", return_value="   ")
    def test_add_task_empty_title(self, mock_input):
        """Ошибочный сценарий: пустое название не должно добавлять задачу."""
        tasks = {}
        with patch("sys.stdout", new_callable=StringIO) as mock_stdout:
            main.add_task(tasks)

        self.assertEqual(tasks, {})
        self.assertIn("название задачи не должно быть пустым", mock_stdout.getvalue())

    @patch("builtins.input", return_value="Вторая задача")
    def test_add_task_generates_unique_id(self, mock_input):
        """Граничный сценарий: новый номер = максимальный существующий + 1."""
        tasks = {1: {"title": "Первая", "done": False},
                 3: {"title": "Третья", "done": True}}
        with patch("sys.stdout", new_callable=StringIO):
            main.add_task(tasks)

        self.assertIn(4, tasks)
        self.assertEqual(tasks[4]["title"], "Вторая задача")
        self.assertEqual(len(tasks), 3)


class TestMarkDone(unittest.TestCase):
    """Тесты для функции mark_done."""

    @patch("builtins.input", return_value="1")
    def test_mark_done_success(self, mock_input):
        """Корректная отметка задачи как выполненной."""
        tasks = {1: {"title": "Задача", "done": False}}
        with patch("sys.stdout", new_callable=StringIO) as mock_stdout:
            main.mark_done(tasks)

        self.assertTrue(tasks[1]["done"])
        self.assertIn("отмечена как выполненная", mock_stdout.getvalue())

    @patch("builtins.input", return_value="99")
    def test_mark_done_nonexistent_id(self, mock_input):
        """Ошибочный сценарий: отметка несуществующей задачи."""
        tasks = {1: {"title": "Задача", "done": False}}
        with patch("sys.stdout", new_callable=StringIO) as mock_stdout:
            main.mark_done(tasks)

        self.assertFalse(tasks[1]["done"])
        self.assertIn("не существует", mock_stdout.getvalue())

    @patch("builtins.input", return_value="abc")
    def test_mark_done_invalid_input(self, mock_input):
        """Граничный сценарий: ввод нечислового номера задачи."""
        tasks = {1: {"title": "Задача", "done": False}}
        with patch("sys.stdout", new_callable=StringIO) as mock_stdout:
            main.mark_done(tasks)
            # Проверяем, что вывелось сообщение об ошибке
            self.assertIn("Ошибка: вы ввели не число. Пожалуйста, введите целое число (например, 1, 2, 3).", mock_stdout.getvalue())
            
        # Проверяем, что статус задачи НЕ изменился (остался False)
        self.assertFalse(tasks[1]["done"])


class TestDeleteTask(unittest.TestCase):
    """Тесты для функции delete_task."""

    @patch("builtins.input", return_value="2")
    def test_delete_task_success(self, mock_input):
        """Корректное удаление существующей задачи."""
        tasks = {1: {"title": "Первая", "done": False},
                 2: {"title": "Вторая", "done": True}}
        with patch("sys.stdout", new_callable=StringIO) as mock_stdout:
            main.delete_task(tasks)

        self.assertNotIn(2, tasks)
        self.assertIn(1, tasks)
        self.assertIn("удалена", mock_stdout.getvalue())

    @patch("builtins.input", return_value="42")
    def test_delete_nonexistent_task(self, mock_input):
        """Ошибочный сценарий: удаление несуществующей задачи."""
        tasks = {1: {"title": "Задача", "done": False}}
        with patch("sys.stdout", new_callable=StringIO) as mock_stdout:
            main.delete_task(tasks)

        self.assertIn(1, tasks)
        self.assertIn("не существует", mock_stdout.getvalue())


class TestShowTasks(unittest.TestCase):
    """Тесты для функции show_tasks."""

    def test_show_tasks_empty(self):
        """Граничный сценарий: пустой список задач."""
        tasks = {}
        with patch("sys.stdout", new_callable=StringIO) as mock_stdout:
            main.show_tasks(tasks)

        self.assertIn("Список задач пуст", mock_stdout.getvalue())

    def test_show_tasks_with_data(self):
        """Корректный вывод задач с сортировкой по номеру и статусами."""
        tasks = {
            2: {"title": "Вторая", "done": True},
            1: {"title": "Первая", "done": False},
        }
        with patch("sys.stdout", new_callable=StringIO) as mock_stdout:
            main.show_tasks(tasks)

        output = mock_stdout.getvalue()
        self.assertIn("1. Первая — не выполнена", output)
        self.assertIn("2. Вторая — выполнена", output)
        # Проверяем порядок вывода: задача 1 раньше задачи 2
        self.assertLess(output.index("1. Первая"), output.index("2. Вторая"))


class TestMainMenu(unittest.TestCase):
    """Тест цикла меню main()."""

    @patch("builtins.input", side_effect=["6"])
    def test_main_exit(self, mock_input):
        """Проверка корректного выхода из программы по пункту 5."""
        with patch("sys.stdout", new_callable=StringIO) as mock_stdout:
            main.main()

        self.assertIn("Выход из программы", mock_stdout.getvalue())

    @patch("builtins.input", side_effect=["99", "6"])
    def test_main_invalid_choice(self, mock_input):
        """Ошибочный сценарий: неверный пункт меню, затем выход."""
        with patch("sys.stdout", new_callable=StringIO) as mock_stdout:
            main.main()

        self.assertIn("неверный пункт меню", mock_stdout.getvalue())


if __name__ == "__main__":
    unittest.main(argv=['first-arg-is-ignored'], exit=False)