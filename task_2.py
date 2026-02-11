import argparse

parser = argparse.ArgumentParser(description='Запись текста в файл Task1_output.txt')

# опциональный аргумент для имени файла

parser.add_argument('-f','--file', help='Имя файла по умолчанию Task2_output.txt',
        default='Task2_output.txt')

args = parser.parse_args()

# запрашиваемый текст
text = input('Введите текст: ')

# запись в текстовый файл

with open(args.file, 'w', encoding='utf-8') as f:
    f.write(text)

print(f"Выходной файл '{args.file}'")