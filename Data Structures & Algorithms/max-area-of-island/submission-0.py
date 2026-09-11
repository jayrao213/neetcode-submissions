class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        directions = [[-1, 0], [1, 0], [0, -1], [0, 1]]
        rows = len(grid)
        cols = len(grid[0])
        area = 0

        def dfs(r, c):
            if r < 0 or c < 0 or r >= rows or c >= cols or grid[r][c] == 0:
                return 0

            res = 1
            grid[r][c] = 0
            for dr, dc in directions:
                res += dfs(r + dr, c + dc)

            return res

        for row in range(rows):
            for col in range(cols):
                area = max(area, dfs(row, col))

        return area

        
        
            

