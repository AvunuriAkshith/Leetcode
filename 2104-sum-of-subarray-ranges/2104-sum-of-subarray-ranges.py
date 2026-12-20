class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        ans = 0
        n = len(nums)
        
        mini = float('inf')
        maxi = float('-inf')
        for i in range(n):
            mini = float('inf')
            maxi = float('-inf')
            for j in range(i,n):
                
                if nums[j] < mini:
                    mini = nums[j]
                if nums[j] > maxi:
                    maxi = nums[j]
                
                ans+= (maxi - mini)

        return ans