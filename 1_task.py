def read_file(file_path):
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            return file.readlines()
    except FileNotFoundError:
        print(f"Ошибка: файл {file_path} не найден")
        exit()


def create_queues(lines):
    queues = []
    for line in lines:
        if line:
            items = [x.strip() for x in line.split(',')]
            queues.append(items)
    if not queues:
        print("Файл пуст")
        exit()
    return queues

def interleave_queues(queues):
    result = []
    while True:
        any_removed = False
        for q in queues:
            if q:
                result.append(q.pop(0))
                any_removed = True
        if not any_removed:
            break
    return result

file_path = input("Введите путь к файлу: ")
lines = read_file(file_path)
queues = create_queues(lines)
result = interleave_queues(queues)
print(f"Результат: {', '.join(result)}")


