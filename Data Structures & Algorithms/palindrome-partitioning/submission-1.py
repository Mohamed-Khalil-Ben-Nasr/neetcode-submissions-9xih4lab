class Solution:
    def partition(self, s: str) -> List[List[str]]:
        res = []
        partition = []

        def isPali(start, end):
            while start < end:
                if s[start] != s[end]:
                    return False
                start += 1
                end -= 1
            return True

        def dfs(i):
            if i == len(s):
                res.append(partition.copy())
                return
            
            for j in range(i, len(s)):
                if isPali(i, j):
                    partition.append(s[i:j+1])
                    dfs(j+1)
                    partition.pop()
            
            return
        
        dfs(0)
        return res

            

            

