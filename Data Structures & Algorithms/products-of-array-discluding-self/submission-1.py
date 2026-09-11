class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        total = 1
        zeroes = set()

        for i, num in enumerate(nums):
            if num != 0:
                total *= num
            else:
                zeroes.add(i)

        output = []

        if len(zeroes) > 1:
            output = [0 for i in range(len(nums))]
        elif len(zeroes) == 1:
            output = [0 for i in range(len(nums))]
            output[zeroes.pop()] = total
        else:
            for num in nums:
                output.append(total // num)
        
        return output
        