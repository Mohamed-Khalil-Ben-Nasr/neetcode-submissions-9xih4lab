class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        # adjusted kadane's algorithm to account for negative nums in the subarray product
        # having only a global max is not sufficient to solve the problem and handle the updates
        # where a minProduct thats negative * negative num can become greater than curMax
        # brute force is to check the product of every subarray and update a global max in O(n**2)
        res = max(nums)
        curMin, curMax = 1, 1
        for num in nums:
            if num == 0:
                curMin, curMax = 1, 1
                continue
            tmp = curMax
            curMax = max(curMax* num, curMin * num, num)
            curMin = min(tmp * num, curMin*num, num)
            res = max(res, curMax)
        
        return res 