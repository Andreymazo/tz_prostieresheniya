
import psycopg2
from psycopg2 import sql

# Подключение к базе данных
def connect_to_db():
    try:
        conn = psycopg2.connect(
            dbname='prostreshen',
            user='postgres',
            password='123456',
            host='localhost',  # или IP адрес вашего сервера
            port='5432'       # стандартный порт для PostgreSQL
        )
        return conn
    except Exception as e:
        print(f"Ошибка подключения к базе данных: {e}")
        return None

# Создание таблицы products
def create_table(conn):
    with conn.cursor() as cur:
        try:
            cur.execute("""
                CREATE TABLE IF NOT EXISTS products (
                    id SERIAL PRIMARY KEY,
                    name VARCHAR(255) NOT NULL,
                    price DECIMAL(10, 2) NOT NULL,
                    quantity INTEGER NOT NULL
                )
            """)
            conn.commit()
            print("Таблица products создана.")
        except Exception as e:
            print(f"Ошибка при создании таблицы: {e}")

# Добавление тестовых продуктов
def add_test_products(conn):
    with conn.cursor() as cur:
        try:
            for i in range(1, 11):
                product_name = f"Product_{i}"
                price = i * 10.0
                quantity = i % 3  # Чтобы получить разные значения количества
                cur.execute("""
                    INSERT INTO products (name, price, quantity) VALUES (%s, %s, %s)
                """, (product_name, price, quantity))
            conn.commit()
            print("Добавлены тестовые продукты.")
        except Exception as e:
            print(f"Ошибка при добавлении продуктов: {e}")

# Возвращает список продуктов с количеством меньше 10
def get_low_quantity_products(conn):
    with conn.cursor() as cur:
        try:
            cur.execute("""
                SELECT id, name, price, quantity FROM products WHERE quantity < 10
            """)
            return cur.fetchall()
        except Exception as e:
            print(f"Ошибка при получении продуктов: {e}")

# Обновляет цену продукта по его имени
def update_product_price(conn, product_name, new_price):
    with conn.cursor() as cur:
        try:
            cur.execute("""
                UPDATE products SET price = %s WHERE name = %s
            """, (new_price, product_name))
            conn.commit()
            if cur.rowcount > 0:
                print(f"Цена продукта {product_name} обновлена до {new_price}.")
            else:
                print(f"Продукт с именем {product_name} не найден.")
        except Exception as e:
            print(f"Ошибка при обновлении цены: {e}")

if __name__ == "__main__":
    conn = connect_to_db()
    if conn:
        create_table(conn)
        add_test_products(conn)

        # Выводим список продуктов с количеством меньше 10
        low_quantity_products = get_low_quantity_products(conn)
        print("Продукты с количеством меньше 10:")
        for product in low_quantity_products:
            print(f"ID: {product[0]}, Name: {product[1]}, Price: {product[2]}, Quantity: {product[3]}")

        # Обновляем цену продукта
        update_product_price(conn, "Product_5", 15.5)

        conn.close()
