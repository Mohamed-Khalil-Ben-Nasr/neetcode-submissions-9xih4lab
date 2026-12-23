class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l, r = 1, max(piles)
        res = float("inf")
        while l <= r:
            k = (l+r) // 2
            timeNeeded = 0
            for i in range(len(piles)):
                timeNeeded += math.ceil(piles[i] / k)
            
            if timeNeeded > h:
                l = k + 1
            else:
                res = min(res, k)
                r = k - 1
        
        return res
            