"""
Проверка теории шести рукопожатий на графе Facebook (SNAP)
"""

import networkx as nx
import matplotlib.pyplot as plt
from collections import deque, Counter
import numpy as np
from tqdm import tqdm   # для прогресс-бара (pip install tqdm)
import time

# ====================== ЗАГРУЗКА ГРАФА ======================
def load_graph(filename):
    G = nx.Graph()
    with open(filename, 'r') as f:
        for line in f:
            if line.startswith('#'):
                continue
            u, v = map(int, line.strip().split())
            G.add_edge(u, v)
    return G


# ====================== BFS ДЛЯ ОДНОЙ ВЕРШИНЫ ======================
def bfs_distances(G, start):
    """Возвращает словарь {вершина: расстояние} от start"""
    distances = {start: 0}
    queue = deque([start])

    while queue:
        current = queue.popleft()
        for neighbor in G.neighbors(current):
            if neighbor not in distances:
                distances[neighbor] = distances[current] + 1
                queue.append(neighbor)
    return distances


# ====================== ПОДСЧЁТ ВСЕХ РАССТОЯНИЙ ======================
def compute_all_distances(G):
    """
    Запускает BFS из каждой вершины и собирает распределение длин путей.
    Возвращает Counter с количеством пар для каждого расстояния.
    """
    dist_counter = Counter()
    nodes = list(G.nodes())

    print(f"Запускаем BFS из {len(nodes)} вершин...")

    for start in tqdm(nodes):
        distances = bfs_distances(G, start)
        for dist in distances.values():
            if dist > 0:  # не считаем расстояние до самой себя
                dist_counter[dist] += 1

    # Каждая пара посчитана дважды (A→B и B→A), поэтому делим на 2
    for d in dist_counter:
        dist_counter[d] //= 2

    return dist_counter


# ====================== СТАТИСТИКА ======================
def compute_statistics(dist_counter):
    total_pairs = sum(dist_counter.values())

    # Среднее
    mean_dist = sum(d * cnt for d, cnt in dist_counter.items()) / total_pairs

    # Мода
    mode = dist_counter.most_common(1)[0][0]

    # Медиана
    sorted_dists = []
    for d in sorted(dist_counter):
        sorted_dists.extend([d] * dist_counter[d])
    median = np.median(sorted_dists)

    # Процент пар ≤ 6
    pairs_le_6 = sum(cnt for d, cnt in dist_counter.items() if d <= 6)
    percent_le_6 = pairs_le_6 / total_pairs * 100

    return {
        'total_pairs': total_pairs,
        'mean': mean_dist,
        'mode': mode,
        'median': median,
        'percent_le_6': percent_le_6,
        'max_distance': max(dist_counter.keys())
    }


# ====================== ВИЗУАЛИЗАЦИЯ ======================
def plot_distribution(dist_counter, stats, filename='distance_distribution.png'):
    distances = sorted(dist_counter.keys())
    counts = [dist_counter[d] for d in distances]

    plt.figure(figsize=(12, 7))
    bars = plt.bar(distances, counts, color='steelblue', edgecolor='black', alpha=0.8)

    # Подсветка зоны ≤ 6
    for i, d in enumerate(distances):
        if d <= 6:
            bars[i].set_color('mediumseagreen')

    plt.axvline(stats['mean'], color='red', linestyle='--', linewidth=2, label=f"Среднее = {stats['mean']:.2f}")
    plt.axvline(stats['median'], color='orange', linestyle='-.', linewidth=2, label=f"Медиана = {stats['median']:.1f}")
    plt.axvline(stats['mode'], color='purple', linestyle=':', linewidth=2, label=f"Мода = {stats['mode']}")

    plt.title('Распределение длин кратчайших путей\n(теория шести рукопожатий)', fontsize=14)
    plt.xlabel('Длина пути (количество рукопожатий)', fontsize=12)
    plt.ylabel('Количество пар пользователей', fontsize=12)
    plt.xticks(distances)
    plt.legend()
    plt.grid(axis='y', alpha=0.3)
    plt.tight_layout()
    plt.savefig(filename, dpi=150)
    plt.show()
    print(f"График сохранён в файл: {filename}")


# ====================== ГЛАВНАЯ ФУНКЦИЯ ======================
def main():
    start_time = time.time()

    # === 1. Загрузка ===
    print("Загружаем граф...")
    G = load_graph('facebook_combined.txt')   # скачайте файл с SNAP
    print(f"Вершин: {G.number_of_nodes()}")
    print(f"Рёбер:  {G.number_of_edges()}")

    # === 2. Расчёт расстояний ===
    dist_counter = compute_all_distances(G)

    # === 3. Статистика ===
    stats = compute_statistics(dist_counter)

    print("\n" + "="*50)
    print("РЕЗУЛЬТАТЫ")
    print("="*50)
    print(f"Всего пар вершин с путём:     {stats['total_pairs']:,}")
    print(f"Максимальное расстояние:      {stats['max_distance']}")
    print(f"Среднее расстояние:           {stats['mean']:.3f}")
    print(f"Медиана:                      {stats['median']:.1f}")
    print(f"Мода:                         {stats['mode']}")
    print(f"Пар с расстоянием ≤ 6:         {stats['percent_le_6']:.2f}%")
    print("="*50)

    print("\nРаспределение расстояний:")
    for d in sorted(dist_counter):
        print(f"  Расстояние {d}: {dist_counter[d]:,} пар")

    # === 4. График ===
    plot_distribution(dist_counter, stats)

    print(f"\nВремя выполнения: {time.time() - start_time:.1f} сек.")


if __name__ == "__main__":
    main()
