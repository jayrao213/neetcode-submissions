class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        def dfs(i, j):
            if i == m - 1 or j == n - 1:
                return 1
            elif i > m - 1 or j > n - 1:
                return 0
            else:
                return dfs(i, j + 1) + dfs(i + 1, j)
        
        return dfs(0, 0)
