class Solution:
    def sortColors(self, nums: list[int]) -> None:
        n = len(nums)
        count = [0]*3
        for i in nums:
            count[i]+=1
        k = 0
        for i in range(len(count)):
            while count[i]>0:
                nums[k] = i
                k+=1
                count[i]-=1