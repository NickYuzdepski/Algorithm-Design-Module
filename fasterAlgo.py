# adj[u] consists of all vertices adjacent to u
adj = [[3], [4], [5], [0, 4, 6], [1, 3, 5, 7], [2, 4], [3, 7], [4, 6, 8], [7]]


def degree_order(adj):
    """Assign an order to each vertex based on its degree.

    Args:
        adj: The adjacency list representation of a graph.

    Returns:
        A list of order values where each order corresponds to the vertex u in
        the provided adjacency list. The order is based on the degree of the 
        vertex.
    """
    # Calculate the degree of each vertex
    degrees = []
    for neighbors in adj:
        deg = len(neighbors)
        degrees.append(deg)

    # Sort the degrees
    sorted_degrees = []
    for deg in degrees:
        sorted_degrees.append(deg)
    sorted_degrees.sort(reverse=True)

    # Create a list of unique degrees
    unique_degrees = []
    for deg in sorted_degrees:
        if len(unique_degrees) == 0 or deg != unique_degrees[-1]:
            unique_degrees.append(deg)

    # Create a mapping from degree to order
    degree_to_order = {}
    rank = 1
    for deg in unique_degrees:
        degree_to_order[deg] = rank
        rank += 1

    # Create the ordering list based on the degree of each vertex
    order = []
    for deg in degrees:
        order.append(degree_to_order[deg])

    return order
