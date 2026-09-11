class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l, r, m_a = 0, len(heights) - 1, 0

        while l < r:
            if heights[l] < heights[r]:
                m_a = max(m_a, (r - l) * heights[l])
                l += 1
            else:
                m_a = max(m_a, (r - l) * heights[r])
                r -= 1
        
        return m_a
