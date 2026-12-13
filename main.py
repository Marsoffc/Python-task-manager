# main.py

CMD_ADD = "1"
CMD_SHOW = "2"
CMD_DONE = "3"
CMD_DELETE = "4"
CMD_EXIT = "6"
CMD_HELP = "5"

def add_task(tasks):
    """Запрашивает название и добавляет новую задачу со статусом «не выполнена»."""
    title = input("Введите название задачи: ").strip()
    if not title:
        print("Ошибка: название задачи не должно быть пустым.")
        return

    # Уникальный номер: на 1 больше максимального существующего (или 1)
    new_id = max(tasks.keys(), default=0) + 1
    tasks[new_id] = {"title": title, "done": False}
    print(f"Задача добавлена с номером {new_id}.")


def show_tasks(tasks):
    """Выводит все задачи в формате «номер. название — статус» или сообщение о пустом списке."""
    if not tasks:
        print("Список задач пуст")
        return

    for task_id in sorted(tasks):
        status = "выполнена" if tasks[task_id]["done"] else "не выполнена"
        print(f"{task_id}. {tasks[task_id]['title']} — {status}")


def _read_task_id(tasks):
    """Вспомогательная функция: корректно считывает номер задачи и проверяет его существование."""
    raw = input("Введите номер задачи: ").strip()
    try:
        task_id = int(raw)
    except ValueError:
        print("Ошибка: вы ввели не число. Пожалуйста, введите целое число (например, 1, 2, 3).")
        return None
    
    if task_id <= 0:
        print("Ошибка: номер задачи должен быть положительным числом.")
        return None

    if task_id not in tasks:
        print(f"Ошибка: задачи с номером {task_id} не существует.")
        return None
    return task_id


def mark_done(tasks):
    """Отмечает задачу с указанным номером как выполненную."""
    task_id = _read_task_id(tasks)
    if task_id is None:
        return
    tasks[task_id]["done"] = True
    print(f"Задача {task_id} отмечена как выполненная.")


def delete_task(tasks):
    """Удаляет задачу с указанным номером."""
    task_id = _read_task_id(tasks)
    if task_id is None:
        return
    del tasks[task_id]
    print(f"Задача {task_id} удалена.")


def main():
    """Точка входа: содержит интерактивное меню и цикл обработки команд пользователя."""
    tasks = {}

    while True:
        print("1 — добавить новую задачу")
        print("2 — показать список")
        print("3 — отметить выполненной")
        print("4 — удалить задачу")
        print("5 — помощь")
        print("6 — выход")
    
        choice = input("Выберите пункт меню: ").strip()

        if choice == CMD_ADD:
             add_task(tasks)
        elif choice == CMD_SHOW:
             show_tasks(tasks)
        elif choice == CMD_DONE:
            mark_done(tasks)
        elif choice == CMD_DELETE:
           delete_task(tasks)
        elif choice == CMD_HELP:
            print("\n=== Помощь ===")
            print("1 — добавить новую задачу")
            print("2 — показать список задач")
            print("3 — отметить задачу выполненной")
            print("4 — удалить задачу")
            print("5 — вызвать эту справку")
            print("6 — выход из программы")
        elif choice == CMD_EXIT:
             print("Выход из программы.")
             break
        else:
            print("Ошибка: неверный пункт меню. Введите число от 1 до 6.")


if __name__ == "__main__":
    main()

