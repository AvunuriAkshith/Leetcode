from collections import deque

class Solution:
    def validPath(self, n: int, edges: list[list[int]], source: int, destination: int) -> bool:

        graph = [[] for _ in range(n)]
        visited: set[int] = set()

        for u, v in edges:
            graph[u].append(v)
            graph[v].append(u)
        
        def dfs(node: int):
            stack: deque[int] = deque([node])

            while stack:
                data = stack.pop()

                if data == destination:
                    return True
                
                for i in graph[data]:
                    if i not in visited:
                        visited.add(i)
                        stack.append(i)
                    
            return False

        return dfs(source)