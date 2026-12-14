def has_cycle_4(adj, n):
	for u in range(1, n + 1):
		for v in range(u + 1, n + 1):
			if len(adj[u] & adj[v]) >= 2:
				return 1
	return -1		
with open("sqaure_grpah_dataset.txt") as f:
	tokens = iter(map(int, f.read().split()))
	k = next(tokens)
	results = []
	for _ in range(k):
		n = next(tokens)
		m = next(tokens)
		adj = {i: set() for i in range(1, n + 1)}
		for _ in range(m):
			a = next(tokens)
			b = next(tokens)
			adj[a].add(b)
			adj[b].add(a)
		results.append(has_cycle_4(adj, n))
	print(*results)