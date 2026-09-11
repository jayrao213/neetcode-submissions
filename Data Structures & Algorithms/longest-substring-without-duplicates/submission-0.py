class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        L, length = 0, 0

        max_l = 0

        letters = set()

        for R in range(len(s)):
            while s[R] in letters:
                letters.remove(s[L])
                length -= 1
                L += 1
            
            letters.add(s[R])
            length += 1
            max_l = max(max_l, length)

        return max_l
            
