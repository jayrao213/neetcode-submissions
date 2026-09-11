class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hash_set = set()

        for i in range(len(nums)):
            for j in hash_set:
                if nums[i] + nums[j] == target:
                    return [j, i]
            hash_set.add(i)

        return []