class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        i = 0
        for j in range(nums):
            if nums[j] != val:
                nums[i] = val
                i += 1
        return i