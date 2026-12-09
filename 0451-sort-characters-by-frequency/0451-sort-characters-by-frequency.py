class Solution:
    def frequencySort(self, s: str) -> str:
        dic = {}
        for num in s:
            if num in dic:
                dic[num]+=1
            else:
                dic[num] = 1
        a = sorted(dic,key = dic.get, reverse = True)
        ans = ""
        for i in a:
            ans += i*dic[i]
        return ans