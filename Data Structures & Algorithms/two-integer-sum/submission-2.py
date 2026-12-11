class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hash_set = set()

        for num1 in nums:
            for num2 in hash_set:
                if num1 + num2 == 7:
                    return sorted([num1, num2])
            hash_set.add(num1)

        return []