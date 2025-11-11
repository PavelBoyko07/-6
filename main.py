# Задание 1. Слияние нескольких файлов
# Напишите программу, которая объединяет содержимое всех файлов из папки texts/ в один файл merged.txt.
# Подсказка:
# Используйте модуль os и os.listdir() для получения списка файлов.
# Читайте каждый файл в режиме "r" и записывайте содержимое в merged.txt в режиме "a".
# Не забудьте добавить \n между файлами.
# try:
#     with open('arkan.txt', 'r', encoding='utf-8') as file1:
#         content = file1.read()

#     with open('merged.txt', 'a', encoding='utf-8') as file2:
#         file2.write(content)

#     print("Файл pachtet.txt успешно скопирован в merged.txt.")
# except FileNotFoundError:
#     print("Файл arkan.txt не найден.")

# Задание 2. Подсчёт статистики по файлу
# Напишите программу, которая читает текстовый файл report.txt и выводит статистику:
# количество строк,
# количество слов,
# количество символов.
# Подсказка:
# readlines() → количество строк
# split() → количество слов
# len(text) → количество символов
# Попробуйте сделать форматированный вывод, например:
# with open('coc.txt', 'r', encoding = 'utf-8') as file:
#     content = file.read()
#     linii = content.count("\n") + (1 if content else 0)
#     kolslov = len(content.split())
#     kolsimvolov = len(content)
#     print('Строк:', linii)
#     print('Слов:', kolslov)
#     print('Символы:', kolsimvolov)

# Задание 3. Поиск строк по ключевому слову
# Создайте программу, которая читает файл log.txt и выводит только те строки, где встречается слово "ERROR".
# Подсказка:
# Используйте цикл for line in file:
# Проверяйте наличие подстроки через if "ERROR" in line:
# Можно сделать поиск нечувствительным к регистру: if "error" in line.lower():
# with open('monro.txt', 'r', encoding = 'utf-8') as file:
#     for line in file:
#         if "ERROR" in line:
#             print(line.strip())

# Задание 4. Создание отчёта по оценкам
# Есть файл grades.txt, где каждая строка имеет формат:
# Нужно создать новый файл result.txt, в который записать только студентов с оценкой выше или равной 4.
# Подсказка:
# Разбейте строку методом split()
# Преобразуйте оценку в int()
# Используйте if grade >= 4:
# Для вывода используйте write(f"{name} {grade}\n")
# with open('poplo.txt', 'r', encoding='utf-8') as file_in, \
#      open('paha.txt', 'w', encoding='utf-8') as file_out:
#     for line in file_in:
#         parts = line.strip().split()
#         if len(parts) < 2:
#             continue
#         name = " ".join(parts[:-1])
#         grade = int(parts[-1])
#         if grade == 4:
#             file_out.write(f"{name} {grade}\n")
# print("Файл paha.txt успешно создан.")

# Задание 5. Создание резервной копии
# Напишите программу, которая создаёт резервную копию файла data.txt, добавляя к названию текущую дату, например:
# data_backup_2025-10-22.txt
# Подсказка:
# Импортируйте модуль datetime и получите дату:
# from datetime import date
# today = date.today().isoformat()
# Используйте f-строку для имени файла:
# backup_name = f"data_backup_{today}.txt"
# Скопируйте содержимое исходного файла через read() и write().
# from datetime import date
# today = date.today().isoformat()
# backup_name = f"data_backup_{today}.txt"
# try:
#     with open('makar.txt', 'r', encoding='utf-8') as source, \
#          open(backup_name, 'w', encoding='utf-8') as backup:
#         content = source.read()
#         backup.write(content)
#     print(f"Резервная копия успешно создана: {backup_name}")
# except FileNotFoundError:
#     print("Ошибка: файл makar.txt не найден.")
# except Exception as e:
#     print(f"Произошла ошибка: {e}")