import sqlite3

def setup_db():
    """Создаёт локальную учебную базу с таблицей users и двумя вымышленными записями."""
    conn = sqlite3.connect("practice5/users_demo.db")
    cursor = conn.cursor()
    cursor.execute("DROP TABLE IF EXISTS users")
    cursor.execute("CREATE TABLE users (id INTEGER PRIMARY KEY, name TEXT)")
    cursor.execute("INSERT INTO users (name) VALUES (?)", ("Алиса",))
    cursor.execute("INSERT INTO users (name) VALUES (?)", ("Боб",))
    conn.commit()
    return conn


def unsafe_search(conn, user_input):
    """Небезопасный вариант: строка собирается конкатенацией (уязвимо к SQL-инъекции)."""
    cursor = conn.cursor()
    query = "SELECT name FROM users WHERE name = '" + user_input + "'"
    print("\nНебезопасный запрос:", query)
    try:
        cursor.execute(query)
        print("Результат:", cursor.fetchall())
    except sqlite3.Error as e:
        print("Ошибка SQL:", e)


def safe_search(conn, user_input):
    """Безопасный вариант: параметризованный запрос."""
    cursor = conn.cursor()
    query = "SELECT name FROM users WHERE name = ?"
    print("\nБезопасный запрос (с параметром):", query, "| параметр =", repr(user_input))
    cursor.execute(query, (user_input,))
    print("Результат:", cursor.fetchall())


if __name__ == "__main__":
    conn = setup_db()

    print("=== Поиск существующего имени: Алиса ===")
    unsafe_search(conn, "Алиса")
    safe_search(conn, "Алиса")

    print("\n=== Поиск несуществующего имени: Иван ===")
    unsafe_search(conn, "Иван")
    safe_search(conn, "Иван")

    print("\n=== Ввод с кавычкой (проверка защиты): О'Брайен ===")
    unsafe_search(conn, "О'Брайен")
    safe_search(conn, "О'Брайен")

    conn.close()