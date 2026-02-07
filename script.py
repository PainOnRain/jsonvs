import json
import csv

# Путь к твоему JSON-файлу (я хранил в той же папке, где и проект/скрипт)
# Path to your JSON file (I kept it in the same folder as the project/script)
json_file = 'cpu.json'  # введи имя файла | enter the file name

with open(json_file, 'r', encoding='utf-8') as f:
    data = json.load(f)

# Заголовки в порядке столбцов таблицы (без id)
# Headers in the order of table columns (without id)
headers = ['name', 'price', 'core_count', 'core_clock', 'boost_clock', 'microarchitecture', 'tdp', 'graphics']

with open('processors.csv', 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f, quoting=csv.QUOTE_ALL)  # все поля в кавычках — для phpMyAdmin | all fields in quotation marks are for phpMyAdmin
    writer.writerow(headers)
    for item in data:
        writer.writerow([
            item.get('name', ''),
            item.get('price'),
            item.get('core_count'),
            item.get('core_clock'),
            item.get('boost_clock'),
            item.get('microarchitecture', ''),
            item.get('tdp'),
            item.get('graphics', '') or None  # пустая строка → NULL | empty string → NULL
        ])

print("CSV готов: processors.csv — загружай в phpMyAdmin!")
