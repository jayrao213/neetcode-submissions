class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        rows = len(grid)
        cols = len(grid[0])
        queue = deque()
        neighbors = [[-1, 0], [1, 0], [0, -1], [0, 1]]
        res = 0
        fresh = 0

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 2:
                    queue.append((r, c))
        
        while queue:
            for i in range(len(queue)):
                r, c = queue.popleft()
            
                for dr, dc in neighbors:
                    if r + dr in range(rows) and c + dc in range(cols) and grid[r + dr][c + dc] == 1:
                        grid[r + dr][c + dc] = 2
                        queue.append((r + dr, c + dc))

            res += 1
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    fresh += 1

        return res - 1 if fresh == 0 else -1


