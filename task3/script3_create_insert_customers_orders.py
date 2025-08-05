import sqlite3
# Создаем соединение с базой данных
conn = sqlite3.connect('employees.db')
cursor = conn.cursor()

try:
    # 1. Создание таблицы orderes
    cursor.execute('''
      
CREATE TABLE IF NOT EXISTS orders (
    id INTEGER PRIMARY KEY AUTOINCREMENT,  
    customer_id INTEGER NOT NULL,  
    order_date DATE NOT NULL,
    amount DECIMAL(10, 2) NOT NULL,
    FOREIGN KEY (customer_id) REFERENCES customers(id) ON DELETE CASCADE 
);
    ''')

     # 2. Создание таблицы customers
    cursor.execute('''
      
CREATE TABLE IF NOT EXISTS customers (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL
);

    ''')
     # 3. Вставляем значения в customers
    cursor.execute('''
INSERT INTO customers (name) VALUES 
('Иван'), ('Анна'), ('Петр');
    ''')
    # 4. Вставляем значения в orders
    cursor.execute('''
INSERT INTO orders (customer_id, order_date, amount) VALUES 
(1, '2023-01-01', 50.50),
(1, '2023-01-02', 75.25),
(2, '2023-01-03', 45.75),
(3, '2023-01-04', 68.99);      
    ''')
    conn.commit()
except sqlite3.Error as e:
    print(f"Ошибка: {e}")
    # Откат изменений, если что-то пошло не так
    conn.rollback()

finally:
    # Закрываем соединение с базой данных
    cursor.close()
    conn.close()
