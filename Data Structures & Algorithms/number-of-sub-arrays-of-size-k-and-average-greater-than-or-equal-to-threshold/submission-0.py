class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:
        summ = 0
        count = 0
        L = 0

        for R in range(len(arr)):
            if R - L >= k:
                summ -= arr[L]
                L += 1
            
            summ += arr[R]
            
            if R - L == k - 1 and summ / k >= threshold:
                count += 1

        return count 

                