"""
Dijsktra's - shortest path from 1 node to ALL other nodes (greedy algorithm)

Parameters:
- adj[u]: list of (neighbour,weight) pairs
- src: starting vertex

- works on weighted graphs, but edge weights can't be negative
- works on directed/undirected graphs

- ofc it returns a desired result if the entire graph is conencted

- TC: O((V+E)logV)
    The logV comes from the fact that we might enqueue all E edges, but in a simple graph with no self loops and duplicate edges, we will have E ≤ V^2 edges
    For the V + E part, the E is from the fact we might inspect each edge once during relaxation and end up pushing it onto heap
    For the V part, we pop V times to finalise shortest distance
"""
import heapq

def dijkstra(adj: list[list[tuple[int, int]]], src: int) -> list[int]:
    nVertices = len(adj)
    # First initialise a min distance array
    minDistances = [float('inf')] * nVertices

    # the vertex we start from will ofc have distance 0 as we are already standing there
    minDistances[src] = 0

    # we need a PQ, as we always want to look at the node we can get to with minimum distance
    pq = []
    heapq.heappush(pq, (0, src))

    # we will keep running this while we haven't visited other nodes
    while pq:
        currDistance, currNode = heapq.heappop(pq)

        # what we store in the pw might be a stale entry
        if currDistance > minDistances[currNode]:
            continue

        # now we look at the outgoing edges of `currNode`
        for neighbour, weight in adj[currNode]:
            # if the distance to travel to the neighbour node is less than what we store in the min distances, we want to "relax" the edge
            if currDistance + weight < minDistances[neighbour]:
                minDistances[neighbour] = currDistance + weight
                # we then want to consider it a next edge to look at
                heapq.heappush(pq, (currDistance + weight, neighbour))


    return minDistances

"""
Bellman ford algorithm - single source shortest path

- works on weighted graphs, edge weights can be negative, but negative cycles are not allowed <- negative cycles can be detected
- works on directed/undirected graphs

At most, there will be |V| - 1 edges in a path from a node to another (a path with no cycles), hence we only iterate |V| - 1 times

- TC: O(VE), well V is really |V| - 1, but in Big O, it becomes V. E is because we look at all edges per iteration
- SC: O(V)
"""
def bellman_ford(v: int, edges: list[tuple[int, int, int]], start: int) -> list[int]:
    # First initialise a min distance array
    minDistances = [float('inf')] * v

    # the vertex we start from will ofc have distance 0 as we are already standing there
    minDistances[start] = 0

    # repeat V - 1 times
    for _ in range(v - 1):
        # each iteration looks at all edges
        improved = False
        for src, dest, weight in edges:
            if minDistances[src] != float('inf') and minDistances[src] + weight < minDistances[dest]:
                improved = True
                minDistances[dest] = minDistances[src] + weight

        # short circuit if we are no longer improving distances
        if not improved:
            break

    # We can do 1 final check to see if there is any negative cycles
    for src, dest, weight in edges:
        if minDistances[src] != float('inf') and minDistances[src] + weight < minDistances[dest]:
            raise ValueError("Graph contains negative cycles")

    return minDistances

"""
Floyd Warshall algorithm - all source shortest path


- works on weighted graphs, edge weights can be negative, but negative cycles are not allowed <- negative cycles can be detected
- works on directed/undirected graphs

- TC: O(V^3)
- SC: O(V^2)
"""
def floyd_warshall(nVertices: int, edges: list[tuple[int, int, int]]) -> list[list[float]]:
    # initialise result matrix
    minDistance = [[float('inf') for _ in range(nVertices)] for _ in range(nVertices)]

    # initialise self edges to be 0, i.e. travelling from vertex 1 to vertex 1
    for i in range(nVertices):
        minDistance[i][i] = 0

    # initialise edges part of given `edges` to be the edge weight
    for v, u, weight in edges:
        minDistance[v][u] = min(minDistance[v][u], weight)

    # main algo with triple for loop
    for intermediate in range(nVertices):
        for start in range(nVertices):
            for end in range(nVertices):
                if minDistance[start][end] > minDistance[start][intermediate] + minDistance[intermediate][end]:
                    minDistance[start][end] = minDistance[start][intermediate] + minDistance[intermediate][end]

    # Detect i there are negatice cycles
    for i in range(nVertices):
        if minDistance[i][i] < 0:
            raise ValueError("Graph contains negative cycles")

    return minDistance

