def analyze_numbers(input_list):
    # Уникальные числа
    unique_numbers = set(input_list)
    
    # Количество уникальных чисел
    num_unique_numbers = len(unique_numbers)
    
    # Второе по величине число в списке
    sorted_list = sorted(set(input_list), reverse=True)
    second_largest = sorted_list[1] if len(sorted_list) > 1 else None
    
    # Числа, делящиеся на 3 без остатка
    divisible_by_three = [num for num in input_list if num % 3 == 0]
    
    return {
        "unique_numbers": num_unique_numbers,
        "second_largest_number": second_largest,
        "numbers_divisible_by_three": divisible_by_three
    }


if __name__ == "__main__":
    # Пример использования функции
    input_list = [10, 20, 30, 40, 50, 30, 20]
    result = analyze_numbers(input_list)
    print("Уникальные числа:", result["unique_numbers"])
    print("Второе по величине число:", result["second_largest_number"])
    print("Числа, делящиеся на 3:", result["numbers_divisible_by_three"])
    

