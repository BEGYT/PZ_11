import string

def task1():
    numbers = [12, -5, 23, -8, 45, -12, 67, 3, -1, 90]
    with open('numbers.txt', 'w', encoding='utf-8') as f:
        f.write(' '.join(map(str, numbers)))
    
    with open('numbers.txt', 'r', encoding='utf-8') as f:
        data = f.read()
        num_list = list(map(int, data.split()))
    
    count = len(num_list)
    min_element = min(num_list)
    max_element = max(num_list)
    multiplied = [x * max_element for x in num_list]
    
    with open('result_1.txt', 'w', encoding='utf-8') as f:
        f.write("Исходные данные:\n")
        f.write(data + "\n")
        f.write(f"Количество элементов: {count}\n")
        f.write(f"Минимальный элемент: {min_element}\n")
        f.write(f"Элементы, умноженные на первый максимальный элемент ({max_element}):\n")
        f.write(' '.join(map(str, multiplied)) + "\n")
    
    print("Задача 1 выполнена. Результат в файле 'result_1.txt'.")

def task2():
    try:
        with open('text18-4.txt', 'r', encoding='utf-8') as f:
            lines = f.readlines()
        
        print("Содержимое файла text18-4.txt:")
        for line in lines:
            print(line, end='')
        
        letter_count = sum(1 for line in lines for char in line if char.isalpha())
        print(f"\nКоличество букв в тексте: {letter_count}")
        
        lower_lines = [line.lower() for line in lines]
        
        with open('result_2.txt', 'w', encoding='utf-8') as f:
            f.writelines(lower_lines)
        
        print("Задача 2 выполнена. Результат в файле 'result_2.txt'.")
    
    except FileNotFoundError:
        print("Файл text18-4.txt не найден. Создайте его с текстом стихотворения.")

if __name__ == '__main__':
    print("Практическое занятие №11. Вариант 4")
    print("=" * 50)
    task1()
    task2()
    print("=" * 50)
    print("Работа завершена.")