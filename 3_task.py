def read_matrix_from_file(filename):
    try:
        with open(filename, 'r') as file:
            lines = file.readlines()
            matrix = []
    except FileNotFoundError:
        print(f"Ошибка: файл {filename} не найден")
        exit()

    for line in lines:
            row = list(map(int, line.strip().split()))
            matrix.append(row)

    n = len(matrix)
    for row in matrix:
        if len(row) != n:
            print("Матрица не является квадратной")
            exit()

    return matrix

def find_root_candidate(matrix):
    n = len(matrix)
    min_connections = n
    root_candidate = 0

    for i in range(n):
        connections = sum(matrix[i])
        if connections < min_connections:
            min_connections = connections
            root_candidate = i
    return root_candidate

def build_oriented_tree(matrix, root):
    n = len(matrix)
    tree = [[] for _ in range(n)]
    visited = [False] * n

    def dfs(node, parent):
        visited[node] = True
        for neighbor in range(n):
            if matrix[node][neighbor] == 1 and neighbor != parent and not visited[neighbor]:
                tree[node].append(neighbor)
                dfs(neighbor, node)

    dfs(root, -1)
    return tree


def find_lca(tree, root, u, v):
    stack = [(root, [root])]
    path_u = None
    path_v = None

    while stack and (path_u is None or path_v is None):
        node, path = stack.pop()

        if node == u:
            path_u = path.copy()
        if node == v:
            path_v = path.copy()
        for child in tree[node]:
            stack.append((child, path + [child]))

    if path_u is None or path_v is None:
        return None

    lca = root
    min_len = min(len(path_u), len(path_v))

    for i in range(min_len):
        if path_u[i] == path_v[i]:
            lca = path_u[i]
        else:
            break

    return lca


def main():
    filename = input("Введите имя файла с матрицей: ")
    matrix = read_matrix_from_file(filename)

    if matrix is None:
        return

    root_candidate = find_root_candidate(matrix)
    tree = build_oriented_tree(matrix, root_candidate)

    try:
        u = int(input("Введите первую вершину: "))
        v = int(input("Введите вторую вершину: "))
    except ValueError:
        print("Ошибка: введите целые числа")

    if u < 0 or u >= len(matrix) or v < 0 or v >= len(matrix):
        print("Вершины выходят за пределы допустимого диапазона")
        return

    lca = find_lca(tree, root_candidate, u, v)
    if lca is not None:
        print(f"Наименьший общий предок вершин {u} и {v}: {lca}")
    else:
        print("Не удалось найти LCA")

main()