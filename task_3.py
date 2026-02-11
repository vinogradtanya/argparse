import argparse

parser = argparse.ArgumentParser(description='Запись текста в файл Task1_output.txt')

# опциональный аргумент для имени файла без значения по умолчанию

parser.add_argument('-f','--file', help='Имя файла по умолчанию Task2_output.txt',)

args = parser.parse_args()

# валидация 1: обязательность аргумента
if not args.file:
    parser.error('ОШИБКА: имя файла обязательно! Используйте флаг -f или --file\n'
                 'Пример: python task_2.py -f мой_файл.txt')

# валидация 2: проверка на пустое имя
if not args.file.strip():
    parser.error('ОШИБКА: Имя файла не может быть пустым')

# валидация 3: проверка формата файла
if not args.file.strip().endswith('.txt'):
    parser.error(f'ОШИБКА: Имя файла "{args.file}" должно заканчиваться на .txt')

# запрашиваемый текст
text = input('Введите текст: ')

# запись в текстовый файл
try:
    with open(args.file, 'w', encoding='utf-8') as f:
        f.write(text)

    print(f"Выходной файл '{args.file}'")
except Exception as e:
    print(f'Ошибка записи файла: {e}')


