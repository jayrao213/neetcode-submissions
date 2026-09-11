class Solution:
    def intersection(self, nums1: List[int], nums2: List[int]) -> List[int]:
        res = []
        if len(nums1) < len(nums2):
            for n in nums1:
                if n in nums2 and n not in res:
                    res.append(n)
        else:
            for n in nums2:
                if n in nums1 and n not in res:
                    res.append(n)


        return res