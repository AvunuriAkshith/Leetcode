class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        stack = []
        res=[]
        d = {}
        for num in nums2:
            while stack and stack[-1] < num: 
                d[stack.pop()] = num
            stack.append(num)
        for i in nums1:
            if i in d:
                res.append(d[i])
            else:
                res.append(-1)
        return res