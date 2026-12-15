"""
Dijsktra's - shortest path from 1 node to ALL other nodes

Parameters:
- adj[u]: list of (neighbour,weight) pairs
- src: starting vertex

- works on weighted graphs, but edge weights can't be negative
- works on directed/undirected graphs

- ofc it returns a desired result if the entire graph is conencted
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

