class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        ss = set(wordDict)
        dp = [False for i in range(len(s)+1)]
        dp[len(s)] = True
        
        for i in range(len(s)-1, -1, -1):
            for j in range(i, len(s)):
                # it doesnt matter if we explore all possible ways to partition starting from pos = i
                # we only need to find one so that its true
                if s[i:j+1] in ss and dp[j+1]:
                    dp[i] = True
                    break
        
        return dp[0]
            
                
            