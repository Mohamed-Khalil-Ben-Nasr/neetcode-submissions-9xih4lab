class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        dirs = [[0,1], [0,-1],[1,0],[-1,0]]
        q = deque([])
        visited = set()
        rows, cols = len(grid), len(grid[0])
        for row in range(rows):
            for col in range(cols):
                if grid[row][col] == 0:
                    q.append([row, col])
                    visited.add((row,col))
    
        distance = 0
        while q:
            for i in range(len(q)):
                row,col = q.popleft()
                grid[row][col] = distance
                for dr, dc in dirs:
                    nr, nc = row+dr, col+dc
                    if (nr < 0 or nc < 0 or nr >= rows or nc >= cols
                    or (nr, nc) in visited or grid[nr][nc] == -1):
                        continue
                    # the first time the cell is visited, it has to be via the shortest path, because bfs goes level by level
                    visited.add((nr, nc))
                    q.append([nr, nc])
            distance += 1
            