class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        grid = []
        for row in matrix:
            for item in row:
                grid.append(item)
        
        L, R = 0, len(grid) - 1

        while L <= R:
            mid = (L + R) // 2

            if target < grid[mid]:
                R = mid - 1
            elif target > grid[mid]:
                L = mid + 1
            else:
                return True
        return False
