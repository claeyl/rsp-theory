"""
Dijkstra's algorithm

adj[u]: list of (neighbour,weight) pairs
src: starting vertex

Returns the shortest distance from `src` to every vertex
Returns `float('inf') for unreachable vertices

Note: assume all edge weights are non-negative
"""
import heapq

def dijkstra(adj: list[list[tuple[int, int]]], src: int) -> list[int]:
    nVertices = len(adj)
    minDistances = [float('inf')] * nVertices

    minDistances[src] = 0
    pq: list[tuple[int, int]] = []
    heapq.heappush(pq, (0, src))

    while pq:
        currDistance, currNode = heapq.heappop(pq)

        if currDistance > minDistances[currNode]:
            continue

        for neighbourDistance, neighbourNode in adj[currNode]:
            nextPotentialDistance = currDistance + neighbourDistance
            if nextPotentialDistance < minDistances[neighbourNode]:
                minDistances[neighbourNode] = nextPotentialDistance
                heapq.heappush(pq, (nextPotentialDistance, neighbourNode))

    return minDistances
