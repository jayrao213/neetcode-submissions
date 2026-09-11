class Solution:
    def canJump(self, nums: List[int]) -> bool:
        index = 0

        for i, num in enumerate(nums):
            if i > index:
                return False
            cur = i + num
            index = max(index, cur)
        
        return True