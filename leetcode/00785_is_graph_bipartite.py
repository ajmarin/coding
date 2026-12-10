class Solution:
    def isBipartite(self, graph: list[list[int]]) -> bool:
        color = [-1] * len(graph)

        def paint(u: int, c: int) -> bool:
            color[u] = c
            c = 1 - c
            return all(
                color[v] == c or (color[v] == -1 and paint(v, c)) for v in graph[u]
            )

        return all(color[i] != -1 or paint(i, 0) for i in range(len(graph)))
