class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        i, j = 0, 0
        while True:
            if nums[i] == nums[j] and i != j:
                return nums[i]
            i  = (i + 1) % len(nums)
            j  = (j + 2) % len(nums)
