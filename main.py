import codecs
import re
from itertools import zip_longest
import csv

task1 = codecs.open('task1-ru.txt', "r", "utf_8_sig").read()

task2 = codecs.open('task2.html', 'r', "utf_8_sig").read()

task3 = codecs.open('task3.txt', 'r', "utf_8_sig").read()

#Все слова, начинающиеся с буквы "с"; все слова, перед которыми стоит "и" или "the"

result_1 = re.findall(r"\bс\w*|\b(?:и|the) +\b\w+", task1)
print('Первое задание:', result_1)


#Все названия используемых шрифтов.

result_2 = re.findall(r"\b(?:font-family: )\'(.*)\'", task2)
print('Второе задание:', result_2)

# Приведите эту базу данных в нормальный вид, расположив данные в вышеуказанном порядке.
# Для этого при помощи регулярных выражений выделите из файла данные каждого вида,
# составьте из них таблицу и сохраните как файл формата csv

#ID, фамилия, электронная почта, дата регистрации и сайт

result_3_id = re.findall(r"\b\d+(?= )", task3) #айди
result_3_surname = re.findall(r"\b[A-Z][a-z]+(?= )", task3)
result_3_mail = re.findall(r"\b[a-z\.\-0-9]+@[a-z\.\-0-9]+(?= )", task3)
result_3_date = re.findall(r"\b\d{4}-\d{2}-\d{2}+(?= )", task3)
result_3_website = re.findall(r"\b[a-zA-Z0-9/\.\-]+://[a-zA-Z0-9/\.\-]+(?= )", task3)
print('Третье задание:')
print(result_3_id)
print(result_3_surname)
print(result_3_mail)
print(result_3_date)
print(result_3_website)

with open('task3.csv', 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerow(['ID', 'Фамилия', 'Эл. почта', 'Дата регистрации', 'Сайт'])  # заголовки
    for row in zip_longest(result_3_id, result_3_surname, result_3_mail, result_3_date, result_3_website, fillvalue=''):
        writer.writerow(row)