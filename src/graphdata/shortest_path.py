import math

def build_graph_from_edges(_edges):
    """
    Build graph from definiton of weighted edges (triples).
    - input: list of weighted edge def, e.g. [('A', 'B', 2), ... ]
    - return: dict of weighted edges for each node (tuples), e.g. {
        'A': [('B', 2), ('C', 8)],
        'B': [('A', 2), ('C', 5), ('E', 6)],
        'C': [('A', 8), ('B', 5)]
      }
    """
    #
    return { 'S': [0, 'E'], 'E': [0, 'S'] }

#
# see: FelixTechTips: "Dijkstras Shortest Path Algorithm Explained",
#  - https://www.youtube.com/watch?app=desktop&v=bZkzH5x0SKU
#
def dijkstra_shortest_path(g, start):
    """
    Compute shorted path in graph using Dijkstra's algorithm.
    - input: graph as dict of weighted edges for each node, start node
    - output: memo table with shortest distances for a given start node, e.g.
        { 'A': [0, None], 'B': [2, 'A'], 'C': [12, 'F'], ... }
    """
    #
    return { 'S': [0, 'E'], 'E': [0, 'S'] }


def print_path(start, end, memo):
    """
    Output path from memo table starting from end node in reverse order.
    """
    if start==end:
        return start
    return f'{print_path(start, memo[end][1], memo)} -> {end}'
