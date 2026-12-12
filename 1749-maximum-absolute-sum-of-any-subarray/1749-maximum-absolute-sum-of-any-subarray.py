class Solution:
    def maxAbsoluteSum(self, nums: list[int]) -> int:
        maxi = 0
        mini = 0

        s1 = 0
        s2 = 0
        for i in nums:
            s1 = max(i, s1+i)
            maxi = max(maxi, s1)
            
            s2 = min(i, s2+i)
            mini = min(mini, s2)
        return max(maxi, abs(mini))