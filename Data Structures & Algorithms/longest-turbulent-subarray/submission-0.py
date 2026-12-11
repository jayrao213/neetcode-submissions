class Solution:
    def maxTurbulenceSize(self, arr: List[int]) -> int:
        max_len = 0
        cur_len = 0

        last = None

        for i in range(len(arr)):
            if not arr[i - 1]:
                max_len += 1
                break

            direction = arr[i] - arr[i - 1]

            if last and ( (direction >= 0 and last >= 0) or (direction <= 0 and last <= 0) ):
                last = direction
                cur_len = 1
            else:
                last = direction
                cur_len += 1
                max_len = max(max_len, cur_len)

        return max_len
