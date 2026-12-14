class Solution:
    def validStrings(self, n: int) -> List[str]:
        li = []
        def generate(n,s=""):
            if len(s) == n:
                li.append(s)
                return
            if s=="" or s[-1]!='0':
                generate(n,s+"0")
            generate(n,s+"1")
        generate(n)
        return li