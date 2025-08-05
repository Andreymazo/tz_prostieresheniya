import sqlite3

# Создаем соединение с базой данных
conn = sqlite3.connect('employees.db')
cursor = conn.cursor()

try:
    # 1. Создание таблицы employees
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS employees (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            position TEXT,
            salary REAL NOT NULL
        );
    ''')

    # 2. Добавление тестовых записей в таблицу
    test_employees = [
        ('Иван', 'Менеджер', 55000),
        ('Анна', 'Разработчик', 60000),
        ('Петр', 'Дизайнер', 45000),
        ('Ольга', 'Бухгалтер', 52000),
        ('Михаил', 'Администратор', 58000)
    ]

    cursor.executemany('INSERT INTO employees (name, position, salary) VALUES (?, ?, ?)', test_employees)

    # Подтверждаем изменения в базе данных
    conn.commit()

    # 3. Вывод всех сотрудников с зарплатой больше 50 000
    cursor.execute('SELECT * FROM employees WHERE salary > 50000')
    high_salary_employees = cursor.fetchall()
    print("Сотрудники с зарплатой больше 50,000:")
    for employee in high_salary_employees:
        print(employee)

    # 4. Обновление зарплаты сотрудника с именем "Иван"
    cursor.execute('UPDATE employees SET salary = 60000 WHERE name = "Иван"')
    conn.commit()

    # 5. Удаление сотрудника с именем "Анна"
    cursor.execute('DELETE FROM employees WHERE name = "Анна"')
    conn.commit()

    print("\nСотрудники после обновлений:")
    cursor.execute('SELECT * FROM employees')
    updated_employees = cursor.fetchall()
    for employee in updated_employees:
        print(employee)

except sqlite3.Error as e:
    print(f"Ошибка: {e}")
    # Откат изменений, если что-то пошло не так
    conn.rollback()

finally:
    # Закрываем соединение с базой данных
    cursor.close()
    conn.close()
