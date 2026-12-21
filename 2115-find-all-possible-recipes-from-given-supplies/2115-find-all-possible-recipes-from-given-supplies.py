from collections import defaultdict, deque
class Solution:
    def findAllRecipes(self, recipes: list[str], ingredients: list[list[str]], supplies: list[str]) -> list[str]:

        graph = defaultdict(list)
        indegree = {}

        for i in range(len(recipes)):
            recipe = recipes[i]
            indegree[recipe] = len(ingredients[i])

            for item in ingredients[i]:
                graph[item].append(recipe)

        q = deque(supplies)

        ans = []

        while q:
            item = q.popleft()

            for recipe in graph[item]:

                indegree[recipe] -= 1

                if indegree[recipe] == 0:
                    ans.append(recipe)
                    q.append(recipe)

        return ans