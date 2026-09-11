class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        rows = len(grid)
        cols = len(grid[0])
        queue = deque()
        fresh = 0
        neighbors = [[-1, 0], [1, 0], [0, -1], [0, 1]]
        res = 0

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    fresh += 1
                elif grid[r][c] == 2:
                    queue.append((r, c))
        
        while fresh > 0 and queue:
            for i in range(len(queue)):
                r, c = queue.popleft()
            
                for dr, dc in neighbors:
                    if r + dr in range(rows) and c + dc in range(cols) and grid[r + dr][c + dc] == 1:
                        grid[r + dr][c + dc] = 2
                        queue.append((r + dr, c + dc))
                        fresh -= 1

            res += 1
        
        return res if fresh == 0 else -1


