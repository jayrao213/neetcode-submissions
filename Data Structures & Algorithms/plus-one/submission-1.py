class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        res = digits
        i = len(digits) - 1
        while i >= 0:
            if res[i] != 9:
                res[i] += 1
                return res
            else:
                res[i] = 0
                i -= 1
        res.insert(0, 1)
        return res