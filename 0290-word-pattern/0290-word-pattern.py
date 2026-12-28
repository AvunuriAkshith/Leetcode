class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        words = s.split()

        if len(pattern) != len(words):
            return False

        d1 = {}
        d2 = {}

        for i in range(len(pattern)):
            ch = pattern[i]
            word = words[i]

            if ch in d1 and d1[ch] != word:
                return False

            if word in d2 and d2[word] != ch:
                return False

            d1[ch] = word
            d2[word] = ch

        return True