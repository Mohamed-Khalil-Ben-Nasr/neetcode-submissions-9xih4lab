class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        # no duplicate sets
        # => all permutations should map to the same canonical order
        # => different permutations are not unique solutions
        # => include/exclude
        # => 0/1 knapsack

        cur = []
        res = []
        def dfs(i):
            nonlocal cur

            if i == len(nums):
                res.append(cur.copy())
                return
            
            # include
            cur.append(nums[i])
            dfs(i+1)
            
            # exclude
            cur.pop()
            dfs(i+1)

            return
        
        dfs(0)
        return res
