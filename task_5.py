import argparse

parser = argparse.ArgumentParser(description='Анализ текстового файла')

# опциональный аргумент для имени файла без значения по умолчанию

parser.add_argument('-f', '--file',default='Task2_output.txt',
                    help='Имя файла по умолчанию Task2_output.txt',)
# флаг для режима чтения
parser.add_argument('-r', '--read', action='store_true',
                    help='Режим чтения: вывести содержимое файла без изменения')

# флаг для аналитики данных в файле
parser.add_argument('-c', '--count', action='store_true',
                    help='Подсчитать строки и слова в файле')

# получаем аргументы из команды
args = parser.parse_args()


# читаем файл до проверки флагов 1 раз
try:
    with open(args.file, 'r', encoding='utf-8') as f:
        content = f.read()
except Exception as e:
    print(f'Ошибка чтения: {e}')
    exit()

# режим чтения
if args.read:
    print(f"\nСодержимое файла'{args.file}'")

    if content.split():
        print("content")
    else:
        print("[файл пустой]")

# режим подсчёта
if args.count:
    # Считаем строки: разбиваем по \n и убираем пустую последнюю строку
    lines = content.split('\n')
    if lines and lines[-1] == '':  # если файл заканчивается \n
        lines.pop()
    count_lines = len(lines)

    # Считаем слова: split() сам найдёт все пробелы/табы/переносы
    count_words = len(content.split())

    # Выводим результат
    print(f"\nСтатистика файла '{args.file}':")
    print(f"Строки : {count_lines}")
    print(f"Слова  : {count_words}")

