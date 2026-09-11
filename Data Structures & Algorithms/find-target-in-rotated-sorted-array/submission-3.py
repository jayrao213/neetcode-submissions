class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l, r = 0, len(nums) - 1

        while l < r:
            m = l + (r - l) // 2

            if nums[m] > nums[r]:
                l = m + 1
            else:
                r = m 

        index = l

        def binary_search(l, r, nums, target):
            while l <= r:
                m = l + (r - l) // 2
                if nums[m] < target:
                    l = m + 1
                elif nums[m] > target:
                    r = m - 1
                else:
                    return m
            return -1

        res = binary_search(0, index - 1, nums, target)
        if res != -1:
            return res
        
        return binary_search(index, len(nums) - 1, nums, target)