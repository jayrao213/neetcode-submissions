class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        L, length = 0, 0

        substring = set()
        max_length = 0

        for R in range(len(s)):
            while s[R] in substring:
                substring.remove(s[L])
                L += 1
                length -= 1
            
            substring.add(s[R])
            length += 1
            max_length = max(max_length, length)

        return max_length

            
