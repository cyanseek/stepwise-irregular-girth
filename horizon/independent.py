"""Check the vertex distances by Floyd-Warshall and the girth by edge removal."""
import json
from collections import Counter,deque
from pathlib import Path
from graph105 import proposed_solution


def verify(data):
    n, edges = data["n"], data["edges"]
    if type(n) is not int or not 8 <= n <= 399 or len(edges) < n:
        raise ValueError("Order or edge count")
    dist = [[n] * n for _ in range(n)]
    adj = [set() for _ in range(n)]
    for u in range(n):
        dist[u][u] = 0
    for u,v in edges:
        if not all(type(x) is int and 0 <= x < n for x in (u,v)):
            raise ValueError("Vertex")
        if u == v or v in adj[u]:
            raise ValueError("Loop or repeated edge")
        adj[u].add(v)
        adj[v].add(u)
        dist[u][v] = dist[v][u] = 1
    for k in range(n):
        for u in range(n):
            a = dist[u][k]
            if a < n:
                for v, b in enumerate(dist[k]):
                    if a + b < dist[u][v]:
                        dist[u][v] = a + b
    diameter = max(map(max,dist))
    if diameter >= n:
        raise ValueError("Disconnected")
    sums = list(map(sum,dist))
    if any(abs(sums[u]-sums[v]) != 1 for u,v in edges):
        raise ValueError("Adjacent transmissions")
    shortest = n+1
    for a,b in edges:
        queue = deque([a])
        levels = {a: 0}
        while queue:
            u = queue.popleft()
            for v in adj[u]:
                if (u == a and v == b) or v in levels:
                    continue
                levels[v] = levels[u] + 1
                queue.append(v)
        if b in levels:
            shortest = min(shortest, 1+levels[b])
    if not 8 <= shortest <= n:
        raise ValueError("Girth")
    return n, len(edges), shortest, diameter, Counter(sums)


if __name__ == "__main__":
    witness = json.loads(Path(__file__).with_name("graph105.json").read_bytes())
    if witness != proposed_solution():
        raise ValueError("JSON mismatch")
    answer = verify(witness)
    if answer != (105, 180, 8, 6, Counter({411:60, 412:45})):
        raise ValueError(answer)
    print("order, size, girth, diameter, transmissions:", answer)
    for bad in (witness["edges"][:-1], witness["edges"] + [[60,0]]):
        try:
            verify(dict(n=105, edges=bad))
        except ValueError as exc:
            print("Rejected control:",exc)
        else:
            raise ValueError("Accepted corrupt input")
