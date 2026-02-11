import argparse

parser = argparse.ArgumentParser(description='Запись текста в файл Task1_output.txt')

# позиционный аргумент - текст для записи

parser.add_argument('text', help='Текст для записи в файл')

args = parser.parse_args()

# запись в текстовый файл

with open('Task1_output.txt', 'w', encoding='utf-8') as f:
    f.write(args.text)

print(f"Выходной файл 'Task1_output.txt'")