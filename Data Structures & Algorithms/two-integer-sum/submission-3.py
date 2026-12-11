class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hash_set = set()

        for i in range(len(nums)):
            for j in range(len(hash_set)):
                if nums[i] + hash_set[j] == 7:
                    return [i, j]
            hash_set.add(i)

        return []