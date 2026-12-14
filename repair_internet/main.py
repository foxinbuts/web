import sys


def solve():
    data = sys.stdin.read().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    m = int(next(it))

    parent = list(range(n + 1))
    rank = [0] * (n + 1)

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(a, b):
        ra, rb = find(a), find(b)
        if ra == rb:
            return
        if rank[ra] < rank[rb]:
            ra, rb = rb, ra
        parent[rb] = ra
        if rank[ra] == rank[rb]:
            rank[ra] += 1

    for _ in range(m):
        u = int(next(it))
        v = int(next(it))
        union(u, v)

    components = len({find(i) for i in range(1, n + 1)})

    labels = [0] * (n + 1)
    label_id = {}
    next_id = 1
    for i in range(1, n + 1):
        root = find(i)
        if root not in label_id:
            label_id[root] = next_id
            next_id += 1
        labels[i] = label_id[root]

    print("Массив островков:", labels[1:])
    print("Число компонент:", components)
    print("Нужно добавить ребер:", components - 1)


if __name__ == "__main__":
    solve()