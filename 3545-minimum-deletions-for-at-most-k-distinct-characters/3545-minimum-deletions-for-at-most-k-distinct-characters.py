class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        dict={}
        for i in s:
            if i in dict:
                dict[i]+=1
            else:
                dict[i]=1
        arr = sorted(dict.values())

        count = 0

        while len(arr) > k:
            count += arr.pop(0)

        return count
