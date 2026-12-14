"""
Поиск слабо связанных вершин в графе автономных систем AS-733
Слабо связанная пара: есть прямое ребро + существует путь длины ≥ 2
Условия: степень каждой вершины ≥ 10
"""

import networkx as nx
from collections import deque

def load_as_graph(filename):
    """Загрузка ненаправленного графа из edge-list"""
    G = nx.Graph()
    with open(filename, 'r') as f:
        for line in f:
            if line.startswith('#') or line.strip() == '':
                continue
            u, v = map(int, line.strip().split())
            G.add_edge(u, v)
    return G


def has_alternative_path(G, u, v):
    """
    Проверяет, существует ли путь между u и v длиной ≥ 2
    (т.е. путь, не использующий прямое ребро u-v)
    """
    # Временно удаляем прямое ребро
    G.remove_edge(u, v)

    # Ищем путь с помощью BFS
    visited = set()
    queue = deque([u])
    visited.add(u)
    found = False

    while queue:
        current = queue.popleft()
        if current == v:
            found = True
            break
        for neighbor in G.neighbors(current):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    # Возвращаем ребро обратно
    G.add_edge(u, v)
    return found


def find_weakly_connected_pair(G, min_degree=10):
    """
    Ищет пару слабо связанных вершин с deg ≥ min_degree
    """
    # Берём только вершины с достаточной степенью
    high_degree_nodes = [n for n in G.nodes() if G.degree(n) >= min_degree]

    print(f"Вершин со степенью ≥ {min_degree}: {len(high_degree_nodes)}")

    # Перебираем рёбра между высокостепенными вершинами
    for u in high_degree_nodes:
        for v in G.neighbors(u):
            if v in high_degree_nodes and u < v:  # чтобы не проверять дважды
                if has_alternative_path(G, u, v):
                    return u, v

    return None, None


def main():
    filename = "as20000102.txt"          # выбранный файл

    print("Загружаем граф...")
    G = load_as_graph(filename)

    print(f"Вершин: {G.number_of_nodes()}")
    print(f"Рёбер:  {G.number_of_edges()}")

    print("\nИщем слабо связанную пару...")
    u, v = find_weakly_connected_pair(G, min_degree=10)

    if u is not None:
        print("\n" + "="*50)
        print("НАЙДЕНА СЛАБО СВЯЗАННАЯ ПАРА")
        print("="*50)
        print(f"Вершина A: {u}  (степень = {G.degree(u)})")
        print(f"Вершина B: {v}  (степень = {G.degree(v)})")
        print(f"Прямое ребро: {u} — {v}")
        print("Существует альтернативный путь длины ≥ 2: ДА")
        print("="*50)
    else:
        print("Подходящая пара не найдена")


if __name__ == "__main__":
    main()
