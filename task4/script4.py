import csv

# data = [("Sergey", "Coder", 20000)]
# columns = ['name', 'position', 'salary']
# with open('test.csv', "w+", newline='') as f:
#     csv.writer(f).writerows(data)

import csv
import sqlite3

# Функция для создания и заполнения CSV-файла
def create_csv_file(filename='employees.csv'):
    with open(filename, mode='w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow(['name', 'position', 'salary'])
        # Добавим тестовые данные
        writer.writerow(['Alice', 'Developer', 10000])
        writer.writerow(['Bob', 'Manager', 15000])
        writer.writerow(['Charlie', 'Developer', 9000])
        writer.writerow(['Diana', 'Analyst', 8000])

# Функция для чтения CSV-файла и записи данных в базу данных SQLite
def load_csv_to_sqlite(csv_filename, db_filename='employees.db'):
    # Подключение к базе данных SQLite
    conn = sqlite3.connect(db_filename)
    cursor = conn.cursor()

    # Создание таблицы
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS employees (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            position TEXT NOT NULL,
            salary REAL NOT NULL
        )
    ''')

    # Чтение данных из CSV и запись в базу данных
    with open(csv_filename, newline='', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            cursor.execute('''
                INSERT INTO employees (name, position, salary) VALUES (?, ?, ?)
            ''', (row['name'], row['position'], float(row['salary'])))

    # Подтверждение изменений
    conn.commit()
    cursor.close()

# Функция для поиска сотрудников по должности
def search_employees_by_position(position, db_filename='employees.db'):
    conn = sqlite3.connect(db_filename)
    cursor = conn.cursor()
    
    cursor.execute('''
        SELECT * FROM employees WHERE position = ?
    ''', (position,))
    results = cursor.fetchall()
    for row in results:
        print(f"ID: {row[0]}, Name: {row[1]}, Position: {row[2]}, Salary: {row[3]}")
    
    cursor.close()

# Функция для обновления зарплаты сотрудника по его имени
def update_employee_salary(name, new_salary, db_filename='employees.db'):
    conn = sqlite3.connect(db_filename)
    cursor = conn.cursor()
    
    cursor.execute('''
        UPDATE employees SET salary = ? WHERE name = ?
    ''', (new_salary, name))
    
    # Подтверждение изменений
    if cursor.rowcount > 0:
        print(f"Зарплата сотрудника {name} обновлена до {new_salary}.")
    else:
        print(f"Сотрудник с именем {name} не найден.")
    
    conn.commit()
    cursor.close()

# Основная часть программы
if __name__ == "__main__":
    # Создаем CSV-файл
    create_csv_file()

    # Загружаем данные из CSV в базу данных SQLite
    load_csv_to_sqlite('employees.csv')

    # Поиск сотрудников по должности (например, все разработчики)
    search_employees_by_position('Developer')

    # Обновление зарплаты сотрудника
    update_employee_salary('Alice', 12000)
    search_employees_by_position('Developer')  # Проверяем обновленную запись
