import argparse
import os.path

parser = argparse.ArgumentParser(description='Работа с текстовым файлом Task2_output.txt')

# опциональный аргумент для имени файла без значения по умолчанию

parser.add_argument('-f', '--file',default='Task2_output.txt',
                    help='Имя файла по умолчанию Task4_output.txt',)
# флаг для режима чтения
parser.add_argument('-r', '--read', action='store_true',
                    help='Режим чтения: вывести содержимое файла без изменения')

args = parser.parse_args()

# режим чтения
if args.read:
    # файл должен существовать
    if not os.path.exists(args.file):
        parser.error(f'ОШИБКА: Файл {args.file} не существует')

# файл должен быть текстовым
    if not args.file.endswith('.txt'):
        parser.error(f'ОШИБКА: Файл {args.file} должен иметь расширение .txt')

    # чтение и вывод содержимого
    try:
        with open(args.file, 'r', encoding='utf-8') as f:
            content=f.read()

        print(f"\nСодержимое файла'{args.file}'")
        print(content if content else '[файл пустой]')
    except Exception as e:
        print(f'Ошибка чтения файла: {e}')


