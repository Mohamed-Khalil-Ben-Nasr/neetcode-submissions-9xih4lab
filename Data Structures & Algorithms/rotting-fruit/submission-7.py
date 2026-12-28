class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        dirs = [[0,1],[0,-1],[1,0],[-1,0]]
        rows, cols = len(grid), len(grid[0])
        q = deque([])
        visited = set()
        numFresh = 0
        numRotten = 0
        for row in range(rows):
            for col in range(cols):
                if grid[row][col] == 1:
                    numFresh += 1
                if grid[row][col] == 2:
                    numRotten += 1
                    q.append([row, col])
                    visited.add((row, col))

        # no fresh
        if numFresh == 0:
            return 0
        
        # there are fresh but no rotten
        if numRotten == 0:
            return -1
        
        res = -1
        while q:
            for i in range(len(q)):
                row, col = q.popleft()
                for dr, dc in dirs:
                    r, c = row+dr, col+dc
                    if (r < 0 or c < 0 or r >= rows or c >= cols
                    or (r, c) in visited or grid[r][c] == 0):
                        continue
                    visited.add((r,c))
                    q.append([r, c])
            res += 1
        
        if len(visited) != numFresh + numRotten:
            return -1
        
        return res
        
