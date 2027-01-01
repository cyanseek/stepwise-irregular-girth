def proposed_solution():
    """105-vertex graph from a cyclic lift of a seven-vertex multigraph."""
    arcs = (
        (0, 1, 0), (0, 2, 0), (0, 3, 0), (0, 3, 6),
        (1, 0, 0), (1, 1, 0), (1, 2, 10), (1, 3, 8),
        (2, 0, 0), (2, 0, 3), (2, 1, 4), (2, 2, 9),
    )
    return {"n": 105, "edges": [
        [15 * i + t, 45 + 15 * j + (t + d) % 15]
        for i, j, d in arcs for t in range(15)
    ]}
