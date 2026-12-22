class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        adj = {}

        for u, v, w in times:
            if u not in adj:
                adj[u] = []
            adj[u].append((v, w))

        dist = [float('inf')]*(n+1)
        dist[k] = 0

        min_heap = [(0, k)]

        while min_heap:
            time, node = heapq.heappop(min_heap)

            if time > dist[node]:
                continue

            for nei, wt in adj.get(node, []):
                if dist[node] + wt < dist[nei]:
                    dist[nei] = dist[node] + wt
                    heapq.heappush(min_heap, (dist[nei], nei))

        res = max(dist[1:])

        return res if res != float('inf') else -1