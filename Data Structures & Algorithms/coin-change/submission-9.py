class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        # subproblem formulation is really important
        # dp[i] represents the minimum number of coins to reach amount = i
        # edge case / base case is dp[0] = 0
        # so start the bottom up dp solution from the direction that starts from the edge case 
        dp = [(amount+1) for i in range(amount+1)]
        dp[0] = 0
        for i in range(1, amount+1):
            for c in coins:
                if i-c >= 0:
                    dp[i] = min(dp[i], 1+dp[i-c])
        
        return dp[amount] if dp[amount]!= amount+1 else -1

        
