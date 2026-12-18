class Solution:
    def destCity(self, paths: list[list[str]]) -> str:
        start = set()

        for u, v in paths:
            start.add(u)

        for u, v in paths:
            if v not in start:
                return v