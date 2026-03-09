def get_container_count():
    try:
        n = int(input("Введите количество контейнеров: "))
    except ValueError:
        print("Ошибка: введите целое число")
        exit()
    if n <= 0:
        print("Ошибка: количество контейнеров должно быть положительным")
        exit()
    return n

def read_containers(n):
    containers = []
    print("Введите содержимое контейнеров:")

    for i in range(n):
        line = input().strip()
        if line == "":
            print("Ошибка: строка не может быть пустой. Введите 0 для пустого контейнера")
            exit()
        if line == "0":
            containers.append([])
        else:
            items = line.split()
            containers.append(items)
    return containers

def check_enough_containers(containers):
    all_elements = []
    for container in containers:
        all_elements.extend(container)
    unique_types = set(all_elements)

    if len(unique_types) > len(containers):
        print(f"\nОшибка: не хватает контейнеров!")
        exit()
    return True

def sort_containers(containers):
    actions = []
    n = len(containers)

    while True:
        moved = False
        for i in range(n):
            if not containers[i]:
                continue

            elem = containers[i][-1]
            for j in range(n):
                if j != i and containers[j] and containers[j][-1] == elem:
                    actions.append(f"{i + 1} {j + 1}")
                    containers[j].append(containers[i].pop())
                    moved = True
                    break
            if not moved:
                for j in range(n):
                    if j != i and not containers[j]:
                        actions.append(f"{i + 1} {j + 1}")
                        containers[j].append(containers[i].pop())
                        moved = True
                        break
            if moved:
                break
        if not moved:
            break

    return actions

n = get_container_count()
containers = read_containers(n)
check_enough_containers(containers)
actions = sort_containers(containers)
print("\nДействия:")
for action in actions:
    print(action)