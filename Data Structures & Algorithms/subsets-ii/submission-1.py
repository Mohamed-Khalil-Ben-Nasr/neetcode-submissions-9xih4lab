class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        cur = []
        res = []
        def dfs(i):
            if i == len(nums):
                res.append(cur.copy())
                return
            
            # include
            cur.append(nums[i])
            dfs(i+1)

            # exclude
            cur.pop()
            i += 1
            while i < len(nums) and nums[i] == nums[i-1]:
                i += 1
            dfs(i)

            return
        
        dfs(0)
        return res
