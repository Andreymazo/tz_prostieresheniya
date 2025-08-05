import sqlite3
# Создаем соединение с базой данных
conn = sqlite3.connect('employees.db')
cursor = conn.cursor()
try:
    # 1. **Найти общую сумму заказов для каждого клиента:**
    cursor.execute('''
    SELECT customer_id, SUM(amount) AS total_amount
    FROM orders
    GROUP BY customer_id;
    ''')
    query1 = cursor.fetchall()
    print("Общая сумма заказов для каждого клиента:")
    for row in query1:
        customer_id, total_amount = row
        print(f"Клиент ID: {customer_id}, Общая сумма: {total_amount}")

    # 2.1 **Найти клиента с максимальной суммой заказов:**
    cursor.execute('''
    SELECT customer_id, MAX(total_amount)
    FROM (
        SELECT customer_id, SUM(amount) AS total_amount
        FROM orders
        GROUP BY customer_id
    ) AS total_orders;
    ''')
    query2 = cursor.fetchall()
    for row in query2:
        print(f' Клиент: {row[0]}, максимальная сумма заказов: {row[1]}')

    # 2.2 **Найти клиента с максимальной суммой заказов:**
    cursor.execute('''
    WITH customer_totals AS (
    SELECT customer_id, SUM(amount) AS total_amount
    FROM orders
    GROUP BY customer_id
    )
    SELECT customer_id, total_amount
    FROM (
        SELECT customer_id, total_amount,
            ROW_NUMBER() OVER (ORDER BY total_amount DESC) AS rn
        FROM customer_totals
    ) AS ranked_totals
    WHERE rn = 1;
    ''')
      # Получаем результаты запроса
    result = cursor.fetchone()
    
    if result:
        customer_id, total_amount = result
        print(f"Клиент с максимальной суммой заказов: ID {customer_id}, Общая сумма: {total_amount}")
    else:
        print("Нет клиентов в таблице orders.")

    # query2_2 = cursor.fetchall()
    # for row in query2:
    #     print(f' Клиент: {row[0]}, максимальная сумма заказов: {row[1]}')
   
    # 3. **Найти количество заказов, сделанных в 2023 году:**
    cursor.execute('''
    SELECT COUNT(*) AS num_orders_2023
    FROM orders
    WHERE strftime('%Y', order_date) = '2023';
    ''')
      # Получаем результаты запроса
    query3 = cursor.fetchone()
    
    if query3:
        print(f"Количество заказов в 2023 году: {query3[0]}")
    else:
        print("Нет заказов в 2023 году.")

    # 4. **Найти среднюю сумму заказа для каждого клиента:**

    cursor.execute('''
    SELECT customer_id, AVG(amount) AS average_amount
    FROM orders
    GROUP BY customer_id;
                   
    ''')
      # Получаем результаты запроса
    query4 = cursor.fetchall()
    
    print("Средняя сумма заказов для каждого клиента:")
    for row in query4:
        customer_id, average_amount = row
        print(f"Клиент ID: {customer_id}, Средняя сумма: {average_amount}")

    

except sqlite3.Error as e:
    print(f"Ошибка: {e}")
    # Откат изменений, если что-то пошло не так
    conn.rollback()

finally:
    # Закрываем соединение с базой данных
    cursor.close()
    conn.close()