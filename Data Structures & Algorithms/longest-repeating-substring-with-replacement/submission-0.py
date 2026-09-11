class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        L, res, mf = 0, 0, 0

        count = {}

        for R in range(len(s)):
            count[s[R]] = 1 + count.get(s[R], 0)
            mf = max(mf, count[s[R]])

            while (R - L + 1) - mf > k:
                count[s[L]] -= 1
                L += 1
            
            res = max(res, R - L + 1)

        return res
