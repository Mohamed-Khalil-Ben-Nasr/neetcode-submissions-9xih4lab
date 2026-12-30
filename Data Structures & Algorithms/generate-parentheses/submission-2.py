class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []
        cur = []
        def dfs(openCount, closeCount):
            if openCount == n and closeCount == n:
                res.append("".join(cur.copy()))
                return
            
            if closeCount < n and openCount > closeCount:
                cur.append(")")
                dfs(openCount, closeCount+1)
                cur.pop()
            
            if openCount < n:
                cur.append("(")
                dfs(openCount+1, closeCount)
                cur.pop()
            
            return

        dfs(0,0)
        return res