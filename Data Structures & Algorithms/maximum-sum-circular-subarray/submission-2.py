class Solution:
    def maxSubarraySumCircular(self, nums: List[int]) -> int:
        cur_max, cur_min = 0, 0
        max_sum, min_sum = nums[0], nums[0]
        total_sum = 0

        for n in nums:
            cur_max = max(cur_max + n, n)
            cur_min = min(cur_min + n, n)

            max_sum = max(max_sum, cur_max)
            min_sum = min(min_sum, cur_min)

            total_sum += n
        
        if total_sum < 0:
            return max_sum
        
        return max(max_sum, total_sum - min_sum)