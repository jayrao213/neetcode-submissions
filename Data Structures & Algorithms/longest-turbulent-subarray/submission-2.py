class Solution:
    def maxTurbulenceSize(self, arr: List[int]) -> int:
        max_len = 1
        cur_len = 1

        last = None

        for i in range(1, len(arr)):
            direction = arr[i] - arr[i - 1]

            if last and ( (direction >= 0 and last >= 0) or (direction <= 0 and last <= 0) ):
                last = direction
                cur_len = 1
            elif direction != 0:
                last = direction
                cur_len += 1
                max_len = max(max_len, cur_len)
            else:
                last = direction
                max_len = max(max_len, cur_len)

        return max_len
