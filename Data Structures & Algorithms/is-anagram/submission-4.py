class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        count_s, count_t = {}, {}

        for c_s, c_t in zip(s, t):
            if c_s in count_s:
                count_s[c_s] += 1
            else:
                count_s[c_s] = 1

            if c_t in count_t:
                count_t[c_t] += 1
            else:
                count_t[c_t] = 1
        
        return count_s == count_t