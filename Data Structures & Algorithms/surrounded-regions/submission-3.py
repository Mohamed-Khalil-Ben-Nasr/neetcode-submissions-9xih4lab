class Solution:
    def solve(self, board: List[List[str]]) -> None:
        rows, cols = len(board), len(board[0])
        dirs = [[0,1], [0,-1],[1,0],[-1,0]]
        q = deque([])
        notSurrounded = set()

        for row in range(rows):
            if board[row][0] == 'O':
                q.append([row, 0])
                notSurrounded.add((row,0))
            if board[row][cols-1] == 'O':
                q.append([row, cols-1])
                notSurrounded.add((row,cols-1))

        for col in range(cols):
            if board[0][col] == 'O':
                q.append([0, col])
                notSurrounded.add((0, col))
            if board[rows-1][col] == 'O':
                q.append([rows-1, col])
                notSurrounded.add((rows-1, col))

        while q:
            row, col = q.popleft()
            for dr, dc in dirs:
                r, c = row+dr, col+dc
                if (r < 0 or c < 0 or r >= rows or c >= cols
                or (r,c) in notSurrounded or board[r][c] == 'X'):
                    continue
                notSurrounded.add((r,c))
                q.append([r,c])
        
        for row in range(rows):
            for col in range(cols):
                if board[row][col] == 'O' and (row,col) not in notSurrounded:
                    board[row][col] = 'X'
        
            
            