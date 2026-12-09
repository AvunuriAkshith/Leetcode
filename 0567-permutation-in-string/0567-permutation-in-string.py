class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:

        s1=list(s1)
        s1.sort()
        k = len(s1)
        li=[]
        for i in range(len(s2)-k+1):
            li = list(s2[i:i+k])
            li.sort()
            if li == s1:
                return True
        else:
            return False