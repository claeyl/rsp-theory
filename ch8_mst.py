import heapq

"""
Prim's algo works on weighted graphs.
Edges can be negative

Can't work with disconnected graphs right out of the box
"""
def prims(graph: dict[int, list[tuple[int, int]]]) -> int:
    numNodes = len(graph)
    mstWeight = 0

    # enqueue first vertex to start
    visited = set([0])

    edgeHeap = [(weight, 0, neighbour) for neighbour, weight in graph[0]]
    heapq.heapify(edgeHeap)

    while len(visited) < numNodes and len(edgeHeap) > 0:
        lowestWeight, fromEdge, toEdge = heapq.heappop(edgeHeap)

        # no need to check fromEdge since the way we enqueue edges ensures fromEdge is always already in visited
        if toEdge in visited:
            continue

        mstWeight += lowestWeight
        visited.add(toEdge)

        for neighbour, weight in graph[toEdge]:
            heapq.heappush(edgeHeap, (weight, toEdge, neighbour))

    return mstWeight


"""
Both the time complexity of `find()` and `union()` is O(α(V)), which is practically constant time O(1)
"""
class UnionFind:
    def __init__(self, numVertices: int):
        self.parent: list[int] = [i for i in range(numVertices)]
        self.size: list[int] = [1] * numVertices

    def find(self, x: int) -> int:
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]

        return x

    def union(self, x: int, y: int) -> bool:
        g1 = self.find(x)
        g2 = self.find(y)

        if g1 == g2:
            return False

        if self.size[g1] > self.size[g2]:
            self.parent[g2] = self.parent[g1]
            self.size[g1] += self.size[g2]
        else:
            self.parent[g1] = self.parent[g2]
            self.size[g2] += self.size[g1]

        return True

"""
TC: O(E log E) for sorting the edges
Don't actually need visited set - can sub it for a count of #edges
"""
def kruskals(graph: dict[int, list[tuple[int, int]]]) -> int:
    # for undirected edges to prevent us from double enqueuing
    edges = [
        (weight, fromEdge, toEdge)
        for fromEdge, edge in graph.items()
            for toEdge, weight in edge
                if fromEdge < toEdge
    ]
    edges.sort(reverse=True)
    dsu = UnionFind(len(graph))

    mstWeight = 0

    numEdges = 0
    while numEdges < len(graph) - 1 and len(edges) > 0:
        edgeWeight, fromEdge, toEdge = edges.pop()

        if dsu.union(fromEdge, toEdge):
            mstWeight += edgeWeight
            numEdges += 1

    return mstWeight