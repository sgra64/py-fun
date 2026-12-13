# from functools import cmp_to_key
# import random
from . import build_graph_from_edges, dijkstra_shortest_path, print_path

def main():
    """
    Main driver that runs when this file is executed by Python interpreter.
    """
    g = build_graph_from_edges((
        ('A', 'B', 2), ('A', 'D', 8),
        ('B', 'D', 5), ('B', 'E', 6),
        ('C', 'E', 9), ('C', 'F', 3),
        ('D', 'E', 3), ('D', 'F', 2),
        ('E', 'F', 1)
    ))
    g2 = build_graph_from_edges((
        ('A', 'B', 3), ('A', 'D', 4), ('A', 'S', 7),
        ('B', 'D', 4), ('B', 'H', 1), ('B', 'S', 2),
        ('C', 'L', 2), ('C', 'S', 3),
        ('D', 'F', 5),
        ('E', 'G', 2), ('C', 'K', 5),
        ('F', 'H', 3),
        ('G', 'H', 2),
        ('I', 'J', 6), ('I', 'K', 4), ('I', 'L', 4),
        ('J', 'K', 4), ('J', 'L', 4)
    ))
    start, end = 'S', 'E'
    memo = dijkstra_shortest_path(g2, start)
    print(f'memo: {memo}')
    #
    path = print_path(start, end, memo)
    print(f'shortest path: {path} (dist={memo[end][0]})')

    # for n in nodes:
    #     print(f'neighbors: {n} -> {[n2 for n2 in neighbors[n]]}')
