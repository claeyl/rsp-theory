"""
A basic representation of a graph using an adjacency list.
For this implementation, have decided to go with an array of arrays to represent a directed, unweighted graph where nodes are simply integers.
- Adv of this is the traversal of neighbouring vertices are efficient - BFS and DFS will be straightforward
- Disadv is that adding an edge and removing an edge is O(d(v)) = O(V) due to array traversal, where d(V) is the out degree of a vertex, but at worst it might have edges to ALL other vertices, hence worst case is O(V)

# Adjacency lists
Pros: more efficient memory usage, especially for sparse graphs
Cons: slower edge existence check

# Adjacency matrices
Pros: fast insertion, deletion and search for edges due to random access property of array 
Cons: waste of memory for sparse graphs (graphs with few edges)
"""
from collections import deque

class AdjacencyList:
    def __init__(self):
        self.graph: list[list[int]] = []

    # O(1) amortised <-- appending to array in SOME cases might cause resizing + copying, degrading to O(n)
    def add_node(self) -> int:
        self.graph.append([])
        return len(self.graph) - 1

    # O(V) <- see explanation at paragraph above
    def add_edge(self, u: int, v: int) -> None:
        # check if vertices are valid
        if not self._valid_vertex(u) or not self._valid_vertex(v):
            raise ValueError(f"Invalid edge, graph only has vertices from 0 to {len(self.graph) - 1}")

        # check if edge already exists
        if not self._has_edge(u, v):
            self.graph[u].append(v)

    # O(V) <- see explanation at paragraph above
    def remove_edge(self, u: int, v: int) -> None:
        if not self._valid_vertex(u) or not self._valid_vertex(v):
            raise ValueError(f"Invalid edge, graph only has vertices from 0 to {len(self.graph) - 1}")

        if self._has_edge(u, v):
            self.graph[u].remove(v)

    # O(V + E)
    def bfs(self, start: int) -> list[int]:
        if not self._valid_vertex(start):
            raise ValueError(f"{start} is not a valid vertex")

        visited: set[int] = set()
        traversal_res = []
        
        def bfs_helper(node: int) -> None:
            q = deque([node])
            visited.add(node)
            traversal_res.append(node)
            
            while len(q) > 0:
                curr_vertex = q.popleft()

                for next_vertex in self.graph[curr_vertex]:
                    if next_vertex not in visited:
                        visited.add(next_vertex)
                        q.append(next_vertex)
                        traversal_res.append(next_vertex)

        bfs_helper(start)
        for node in range(len(self.graph)):
            if node not in visited:
                bfs_helper(node)

        return traversal_res
        

    # O(V + E)
    def dfs(self, start: int) -> list[int]:
        if not self._valid_vertex(start):
            raise ValueError(f"{start} is not a valid vertex")

        visited: set[int] = set()
        traversal_res: list[int] = []

        def dfs_recursive(node: int) -> None:
            if node in visited:
                return

            visited.add(node)
            traversal_res.append(node)
            for neighbour in self.graph[node]:
                dfs_recursive(neighbour)

        dfs_recursive(start)
        for node in range(len(self.graph)):
            if node not in visited:
                dfs_recursive(node)
        
        return traversal_res

    # O(1)
    def _valid_vertex(self, vertex: int) -> bool:
        return (vertex >= 0 and vertex < len(self.graph))

    # O(V)
    def _has_edge(self, u: int, v: int) -> bool:
        return v in self.graph[u]

    # O(V)
    def display_traversal(self, vertex_order: list[int]) -> None:
        print(" -> ".join(map(str, vertex_order)))


## Testing
graph = AdjacencyList()

for i in range(12):
    graph.add_node()

graph.add_edge(2, 4)
graph.add_edge(2, 0)
graph.add_edge(4, 3)
graph.add_edge(4, 1)
graph.add_edge(0, 6)
graph.add_edge(6, 1)
graph.add_edge(1, 5)
graph.add_edge(3, 5)
graph.add_edge(5, 7)
graph.add_edge(5, 7) # Should not double add
graph.add_edge(6, 7)

# 2nd component
graph.add_edge(8, 9)
graph.add_edge(9, 11)
graph.add_edge(10, 11)
graph.add_edge(8, 10)
graph.add_edge(10, 9)

print("bfs: ", end="")
graph.display_traversal(graph.bfs(2))

print("dfs: ", end="")
graph.display_traversal(graph.dfs(2))