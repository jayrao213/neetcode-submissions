class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        if not intervals:
            return []
        intervals.sort(key=lambda x: x[0])

        merged = []
        merged.append(intervals[0])

        for interval in intervals[1:]:
            lastMerged = merged[-1]

            if interval[0] <= lastMerged[1]:
                lastMerged[1] = max(interval[1], lastMerged[1])
            else:
                merged.append(interval)

        return merged
