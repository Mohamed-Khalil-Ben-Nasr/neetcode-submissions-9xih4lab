class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        visited = set()

        def bfs(row, col):
            nonlocal visited
            q = deque([])
            dirs = [[0,1], [0,-1], [1,0], [-1,0]]

            q.append([row, col])
            visited.add((row,col))
            res = 0
            while q:
                curRow, curCol = q.popleft()
                res += 1
                for dr, dc in dirs:
                    r, c = curRow+dr, curCol+dc
                    if (r < 0 or c < 0 or r >= rows or c >= cols
                    or (r,c) in visited or grid[r][c] == 0):
                        continue
                    visited.add((r,c))
                    q.append([r, c])
            return res
            

        res = 0
        for row in range(rows):
            for col in range(cols):
                if grid[row][col] == 0 or (row,col) in visited:
                    continue
                curArea = bfs(row, col)
                res = max(res, curArea)
        
        return res