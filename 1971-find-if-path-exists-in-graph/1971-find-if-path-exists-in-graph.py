class Solution:
    from collections import deque
    def validPath(self, n: int, edges: list[list[int]], source: int, destination: int) -> bool:
        
        graph = {}
        for i in range(n):
            graph[i] = []
        for u, v in edges:
            graph[u].append(v)
            graph[v].append(u)
        def bfs(source,destination):
            q = deque([source])
            visited={source}
            while q:
                data = q.popleft()
                if data == destination:
                    return True
                for i in graph[data]:
                    if i not in visited:
                        visited.add(i)
                        q.append(i)
            return False
        return bfs(source,destination)
