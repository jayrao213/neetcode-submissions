class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        length = len(nums)
        res = len(nums)

        for i, n in enumerate(nums):
            res += i - nums[i]
        
        return res