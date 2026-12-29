class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []
        cur = []
        s = set()
        def dfs(i):
            if i == len(nums):
                res.append(cur.copy())
                return 
            
            for num in nums:
                if num not in s:
                    s.add(num)
                    cur.append(num)
                    dfs(i+1)
                    s.remove(num)
                    cur.pop()
            return
        
        dfs(0)
        return res

        