class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        graph = [[] for _ in range(n)]

        for u, v in edges:
            graph[u].append(v)
            graph[v].append(u)

        visited = set([])

        def dfs(node):
            if node not in visited:
                visited.add(node)

            for neighour in graph[node]:
                if neighour not in visited:
                    dfs(neighour)
        count = 0
        for node in range(n):
            if node not in visited:
                count+=1
                dfs(node)

        return count