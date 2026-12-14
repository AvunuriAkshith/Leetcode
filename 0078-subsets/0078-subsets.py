class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        res = []
        def backtrack(i, curr):
            if i == len(nums):
                res.append(curr[:])
                return
            curr.append(nums[i])
            backtrack(i+1, curr)
            curr.pop()
            backtrack(i+1, curr)
        backtrack(0,[])
        return res
