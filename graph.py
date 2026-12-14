import networkx as nx
import matplotlib.pyplot as plt
from collections import deque

def recursive_bfs(graph, start, distances, visited):
    """Рекурсивный обход в ширину"""
    queue = deque([start])
    visited[start] = True
    distances[start] = 0

    def process_queue():
        if not queue:
            return

        current = queue.popleft()

        for neighbor in range(len(graph)):
            if graph[current][neighbor] == 1 and not visited[neighbor]:
                visited[neighbor] = True
                distances[neighbor] = distances[current] + 1
                queue.append(neighbor)

        process_queue()

    process_queue()


def draw_graph(graph, distances, start):
    """Рисует граф с подписями расстояний"""
    G = nx.Graph()
    n = len(graph)

    # Добавляем рёбра
    for i in range(n):
        for j in range(i + 1, n):
            if graph[i][j] == 1:
                G.add_edge(i, j)

    # Позиции вершин
    pos = nx.spring_layout(G, seed=42)

    # Цвета вершин
    node_colors = []
    for i in range(n):
        if i == start:
            node_colors.append('red')          # стартовая — красная
        elif distances[i] == -1:
            node_colors.append('lightgray')    # недостижимые — серые
        else:
            node_colors.append('skyblue')

    # Подписи: номер вершины + расстояние
    labels = {}
    for i in range(n):
        dist = distances[i]
        labels[i] = f"{i}\n({dist if dist != -1 else '∞'})"

    plt.figure(figsize=(10, 7))
    nx.draw(G, pos,
            node_color=node_colors,
            node_size=1200,
            with_labels=False,
            edge_color='gray',
            width=2)

    nx.draw_networkx_labels(G, pos, labels, font_size=11, font_weight='bold')

    plt.title(f"Граф. Стартовая вершина: {start}\n(в скобках — расстояние)", fontsize=13)
    plt.axis('off')
    plt.tight_layout()
    plt.show()


def main():
    print("Введите количество вершин N:")
    N = int(input())

    print(f"Введите матрицу смежности {N}x{N} (через пробел):")
    graph = []
    for i in range(N):
        row = list(map(int, input().split()))
        graph.append(row)

    print("Введите номер стартовой вершины K (с 0):")
    K = int(input())

    distances = [-1] * N
    visited = [False] * N

    recursive_bfs(graph, K, distances, visited)

    print("\nРезультат (вершина → расстояние):")
    for v in range(N):
        print(f"{v} → {distances[v]}")

    # Рисуем граф
    draw_graph(graph, distances, K)


if __name__ == "__main__":
    main()
