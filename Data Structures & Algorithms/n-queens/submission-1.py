class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        board = [['.'] * n for i in range(n)]
        res = []
        cols = set()
        posDiags = set()
        negDiags = set()
        # each row can only have 1 queen
        def dfs(r):
            if r == n:
                copy = ["".join(row) for row in board]
                res.append(copy)
                return
            
            for c in range(n):
                if (c in cols
                or (r+c) in posDiags
                or (r-c) in negDiags):
                    continue

                cols.add(c)
                posDiags.add(r+c)
                negDiags.add(r-c)
                board[r][c] = 'Q'
                dfs(r+1)
                cols.remove(c)
                posDiags.remove(r+c)
                negDiags.remove(r-c)
                board[r][c] = '.'
            return

        dfs(0)
        return res 