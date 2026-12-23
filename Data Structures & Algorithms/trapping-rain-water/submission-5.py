class Solution:
    def trap(self, height: List[int]) -> int:
        maxLeft = [0 for i in range(len(height))]
        maxRight = [0 for i in range(len(height))]

        for i in range(1, len(height)):
            maxLeft[i] = max(maxLeft[i-1], height[i-1])
        
        for i in range(len(height)-2, -1, -1):
            maxRight[i] = max(maxRight[i+1], height[i+1])
        
        res = 0
        for i in range(len(height)):
            res += max( min(maxLeft[i], maxRight[i]) - height[i], 0 )
        
        return res