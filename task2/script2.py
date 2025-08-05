
def process_employees(employees):
    # Фильтрация имен сотрудников с зарплатой больше 50 000
    high_salary_employees = [employee["name"] for employee in employees if employee["salary"] > 50000]
    
    # Вычисление средней зарплаты всех сотрудников
    total_salaries = sum(employee["salary"] for employee in employees)
    average_salary = total_salaries / len(employees) if len(employees) > 0 else 0
    
    # Сортировка сотрудников по зарплате в порядке убывания
    sorted_employees = sorted(employees, key=lambda x: x["salary"], reverse=True)
    
    return {
        "high_salary_names": high_salary_employees,
        "average_salary": average_salary,
        "sorted_employees": sorted_employees
    }

# Пример использования функции
employees = [
    {"name": "Иван", "position": "разработчик", "salary": 55000},
    {"name": "Анна", "position": "аналитик", "salary": 48000},
    {"name": "Петр", "position": "тестировщик", "salary": 52000},
]

result = process_employees(employees)
print("Сотрудники с зарплатой больше 50,000:", result["high_salary_names"])
print("Средняя зарплата всех сотрудников:", result["average_salary"])
print("Отсортированные сотрудники по зарплате (убывание):")
for employee in result["sorted_employees"]:
    print(employee)
