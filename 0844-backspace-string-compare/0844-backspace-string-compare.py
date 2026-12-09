class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        a=""
        b=""
        for i in s:
            if i=='#':
                a=a[:-1]
            else:
                a+=i
        for i in t:
            if i=='#':
                b=b[:-1]
            else:
                b+=i
        return a==b   