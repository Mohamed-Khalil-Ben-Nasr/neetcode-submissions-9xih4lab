class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        
        # to solve the problem, we basically check all possible partitions
        # invariant is up to pos, we can segment s[:pos] in valid way using the words in dictionary
        # if we had len(s)=3 and we start from pos == 0 or pos == 1, we end up solving the same subproblem
        # for pos == 2, therefore we add a cache so that the first time we try to solve all subproblems for pos = 0, we record the results and use them when backtrack(1) revisits backtrack(2) again
        # optimal structure is when smaller subproblems help figure out the answer for the bigger subproblem
        # in this case the smaller subproblems that we can optimize is starting from the end of the word
        # if the end of the word cant be split in a valid way, then definitely there is no solution for the whole word
        dp = {}
        ss = set(wordDict)
        def backtrack(pos):
            nonlocal s
            if pos in dp:
                return dp[pos]

            if pos == len(s):
                return True
            
            res = False 
            for i in range(pos, len(s)):
                if (s[pos: i+1] in ss and backtrack(i+1)):
                    res = True
            
            dp[pos] = res
            return dp[pos]
        
        return backtrack(0)
            