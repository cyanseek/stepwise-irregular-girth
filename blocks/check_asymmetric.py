"""Independently vary local matching colors and each base vertex's transmission."""
import check_blocks as cb
from itertools import permutations
from collections import Counter

def build_graph(n):
    # Start with a cyclic base, then switch endpoints in one matching.
    base, edges = cb.base(n, 6)
    for a, (i, u, c) in enumerate(edges):
        for b, (j, v, d) in enumerate(edges):
            if i == j or u == v or v in base[i] or u in base[j] or c != d:
                continue
            e = edges.copy()
            e[a] = i,v,c
            e[b] = j,u,d
            h = {z: [] for z in base}
            for x,y,t in e:
                h[x].append(y)
                h[y].append(x)
            if any(len(set(h[x]) & set(h[y])) >= 2 for x in h for y in h if x < y):
                continue
            dist = {r:cb.bfs(h,r) for r in h}
            if len(set(sum(d.values()) for d in dist.values())) > 1:
                return e,h,dist
    raise ValueError("No asymmetric switch found")

def check(n=31):
    edges,h,dist = build_graph(n)
    t = {v: sum(dist[v].values()) for v in h}
    cut = {}
    for i,(u,v,_) in enumerate(edges):
        side = {z for z in h if dist[u][z] < dist[v][z]}
        cut[i] = sum((x in side) != (y in side) for x,y,_ in edges)
    graph = {}
    perm = list(permutations(range(3)))
    for i,(u,v,c) in enumerate(edges):
        for j in range(3):
            w = ("m", i, j)
            for z,g in ((u,j), (v,perm[(i+4)%6][j])):
                color = perm[(z+1)%6][c]
                for side in (0,1):
                    x = ("p", z, side, (g + color*side)%3)
                    graph.setdefault(x,[]).append(w)
                    graph.setdefault(w,[]).append(x)
    sums = {}
    for root in graph:
        i = root[1]
        if root[0] == "m":
            u,v,_ = edges[i]
            twice = 21*(t[u]+t[v])+6*cut[i]+84
        else:
            twice = 42*t[i]+172
        actual = sum(cb.bfs(graph,root).values())
        if twice != 2*actual:
            raise ValueError(root, twice, actual)
        sums[root] = actual
    deltas=Counter(abs(sums[a]-sums[b]) for a in graph if a[0]=="m" for b in graph[a])
    if len(deltas)==1 and 1 in deltas:
        raise ValueError("The switched base must fail the STI condition")
    print("Order",len(graph),"base transmission range",min(t.values()),max(t.values()),
          "cut range",min(cut.values()),max(cut.values()),"edge gaps",sorted(deltas.items()))
if __name__=="__main__":
    check()
