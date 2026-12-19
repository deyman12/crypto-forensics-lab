"""Supersingular isogeny graphs: walking between curves.

Nodes are supersingular elliptic curves (j-invariants
mod p), edges are small-degree isogenies. The graph
is an expander: random walks mix fast, and finding a
path between two given curves is believed hard - the
basis of hash functions (Charles-Goren-Lauter) and,
formerly, SIDH key exchange, broken in 2022 by
Castryck-Decru using the auxiliary torsion points SIDH
published. The graph itself and CGL hashing stand.
This model walks a toy graph with the same shape:
regular, no backtracking.
"""
import hashlib
import random


def toy_graph(nodes: int = 64, degree: int = 3,
              seed: int = 1) -> dict:
    rng = random.Random(seed)
    graph = {i: set() for i in range(nodes)}
    for i in range(nodes):
        while len(graph[i]) < degree:
            j = rng.randrange(nodes)
            if j != i:
                graph[i].add(j)
                graph[j].add(i)
    return {i: sorted(graph[i]) for i in graph}


def walk(graph: dict, start: int, steps: list) -> list:
    path = [start]
    previous = None
    current = start
    for step in steps:
        options = [n for n in graph[current]
                   if n != previous]
        current = options[step % len(options)]
        previous, path = path[-1], path + [current]
    return path


def isogeny_demo() -> dict:
    graph = toy_graph()
    # hash bits drive the walk, CGL-style
    bits = hashlib.sha256(b"message").digest()
    steps = [b % 2 for b in bits[:32]]
    path = walk(graph, 0, steps)
    path2 = walk(graph, 0, steps)
    degrees = [len(graph[i]) for i in graph]
    return {
        "nodes": len(graph),
        "min_degree": min(degrees),
        "walk_length": len(path),
        "deterministic": path == path2,
        "no_backtracking": all(
            path[i] != path[i + 2]
            for i in range(len(path) - 2)),
        "endpoint": path[-1],
    }
