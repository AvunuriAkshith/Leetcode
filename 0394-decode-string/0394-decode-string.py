class Solution:
    def decodeString(self, s: str) -> str:
        stack = []
        ans = ""
        num = 0
        for i in s:
            if i.isdigit():
                num = num*10+int(i)
            elif i == "[":
                stack.append((ans,num))
                ans = ""
                num = 0

            elif i == "]":
                prev,count = stack.pop()
                ans = prev+ans*count
            else:
                ans+=i
        return ans
