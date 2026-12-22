class Solution:
    def minCostConnectPoints(self, points: list[list[int]]) -> int:
        n = len(points)

        visited = [False] * n
        minDist = [float('inf')] * n

        minDist[0] = 0
        cost = 0

        for _ in range(n):
            minimum = float('inf')
            u = -1

            # Find the unvisited point with minimum distance
            for i in range(n):
                if not visited[i] and minDist[i] < minimum:
                    minimum = minDist[i]
                    u = i

            visited[u] = True
            cost += minimum

            # Update distances of remaining points
            x1, y1 = points[u]

            for v in range(n):
                if not visited[v]:
                    x2, y2 = points[v]

                    distance = abs(x1 - x2) + abs(y1 - y2)

                    minDist[v] = min(minDist[v], distance)

        return cost