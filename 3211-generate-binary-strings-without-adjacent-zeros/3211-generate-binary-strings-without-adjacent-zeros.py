class Solution:
    def validStrings(self, n: int) -> List[str]:
        li = []
        def generate(n,s=""):
            if len(s) == n:
                if "00" not in s:
                    li.append(s)
                return
            generate(n,s+"0")
            generate(n,s+"1")
        generate(n)
        return li