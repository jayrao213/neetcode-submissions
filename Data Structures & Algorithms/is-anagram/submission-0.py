class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s = sorted(set(s))
        t = sorted(set(t))

        return True if s == t else False