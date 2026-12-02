class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        # subproblem:
        # dp[i][j] = number of unique ways to reach (m-1, n-1) starting from (i,j)
        # base case is dp[m-1][n-1] = 1
        # to build the dp table, start from solving the subproblem whose dependency is the base case

        dp = [[0 for j in range(n+1)] for i in range(m+1)]
        dp[m-1][n-1] = 1
        dirs = [[0,1], [1,0]]

        for i in range(m-1, -1, -1):
            for j in range(n-1, -1, -1):
                for dr, dc in dirs:
                    r, c = i + dr, j+dc
                    if (r < 0 or r >= m or c < 0 or c >= n):
                        continue
                    dp[i][j] += dp[r][c]
        
        return dp[0][0]