class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        total = 1
        zero_indices = set()
        for i, num in enumerate(nums):
            if num != 0:
                total = total * num
            else:
                zero_indices.add(i)
        
        zero_count = len(zero_indices)

        if zero_count > 1:
            return [0] * len(nums)
        elif zero_count == 1:
            res = [0] * len(nums)
            res[zero_indices.pop()] = total
            return res
        else:
            res = []
            for num in nums:
                res.append(total // num)
            return res