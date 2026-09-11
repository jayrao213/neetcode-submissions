class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) == 0:
            return 0

        hash_set = set(nums)
        max_val = 1

        for i in range(len(nums)):
            if (nums[i] - 1) not in hash_set:
                streak = 1
                j = 1
                while (nums[i] + j) in hash_set:
                    streak += 1
                    j += 1
                max_val = max(max_val, streak)

        return max_val

