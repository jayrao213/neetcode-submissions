class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hm = {}
        for num in nums:
            hm[num] = 1 + hm.get(num, 0)
        
        bh = []
        for key, val in hm.items():
            heapq.heappush(bh, (-val, key))

        res = []

        for i in range(k):
            res.append(heapq.heappop(bh)[1])
        
        return res
