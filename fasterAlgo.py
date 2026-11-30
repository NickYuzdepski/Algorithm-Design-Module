import sys

filename = sys.argv[1]

adj = [[1, 4], [0, 2, 5], [1, 3, 6], [2, 7], [0, 5, 8], [1, 4, 6, 9],
       [2, 5, 7, 10], [3, 6, 11], [4, 9], [5, 8, 10], [6, 9, 11],
       [7, 10]]


def refine_complete_maze(adj: list[list[int]]):
    """Refine a complete maze M represented by the provided adjacency list.

    Args:
        adj: The adjacency list representation of a graph. Note this function
        assumes that the input adjacency list represents a complete maze.

    Returns:
        A refined maze R represented by an adjacency list with the minimum
        number of edges such that for every pair of vertices u and v, the
        distance from u to v in R is at most two units longer than the
        distance from u to v in M.
    """
    # If the adjacency list is empty, return an empty adjacency list
    total = len(adj)
    if total == 0:
        return []

    # Infer adjacency list dimensions
    down_neighbor = None
    for neighbor in adj[0]:
        if neighbor > 1:
            if down_neighbor is None or neighbor < down_neighbor:
                down_neighbor = neighbor

    if down_neighbor is not None:
        # Check if the right neighbor exists
        has_right = False
        for neighbor in adj[0]:
            if neighbor == 1:
                has_right = True
                break

        if has_right:
            m = down_neighbor
            n = total // m
        else:
            # Single column maze
            m = 1
            n = total
    else:
        # Single row maze
        m = total
        n = 1

    refined_adj = []
    for _ in range(total):
        refined_adj.append([])

    def idx(row, col):
        """Convert a (row, col) pair to a vertex index in the adjacency list.

        Args:
            row: The row index of the vertex.
            col: The column index of the vertex.
            
        Returns:
            The vertex index corresponding to the (row, col) pair.
        """
        return row * m + col

    def has_edge(u, v):
        """Check if there is an edge between vertices in the refined adjacency 
        list.
        
        Args:
            u: The index of the first vertex.
            v: The index of the second vertex.
            
        Returns:
            True if there is an edge between u and v, False otherwise.
        """
        if u < 0 or u >= total or v < 0 or v >= total:
            return False
        return v in adj[u] and u in adj[v]

    def add_edge(u, v):
        """Add an edge between vertices u and v in the refined adjacency list.
        
        Args:
            u: The index of the first vertex.
            v: The index of the second vertex.
        
        Returns:
            None
        """
        if not has_edge(u, v):
            return
        if v not in refined_adj[u]:
            refined_adj[u].append(v)
        if u not in refined_adj[v]:
            refined_adj[v].append(u)

    middle_row = n // 2

    # Add edges for the middle row
    for col in range(m - 1):
        u = idx(middle_row, col)
        v = idx(middle_row, col + 1)
        add_edge(u, v)

    # Add vertical connections above middle row
    for row in range(middle_row):
        for col in range(m):
            u = idx(row, col)
            v = idx(row + 1, col)
            add_edge(u, v)

    # Add vertical connections below middle row
    for row in range(middle_row, m - 1):
        for col in range(1, m - 1):
            u = idx(row, col)
            v = idx(row + 1, col)
            add_edge(u, v)

    # Bottom row connections
    if n > 1 and m >= 3:
        bottom_row = n - 1
        add_edge(idx(bottom_row, 0), idx(bottom_row, 1))
        add_edge(idx(bottom_row, m - 2), idx(bottom_row, m - 1))

    return refined_adj


def run_from_file():
    adj = []
    with open(filename, "r") as f:
        for line in f:
            neighbors = [int(x) for x in line.split()]
            adj.append(neighbors)

    refined = refine_complete_maze(adj)
    print("Refined adjacency list for", filename, ":", refined)


run_from_file()
