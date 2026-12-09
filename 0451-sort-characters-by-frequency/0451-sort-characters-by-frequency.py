class Solution:
    def frequencySort(self, s: str) -> str:
        dic = {}
        for num in s:
            if num in dic:
                dic[num]+=1
            else:
                dic[num] = 1
        new_dici = dict(sorted(dic.items(), key=lambda item: item[1], reverse=True))  
        result = [k for k, v in new_dici.items() for _ in range(v)]
        return "".join(result)