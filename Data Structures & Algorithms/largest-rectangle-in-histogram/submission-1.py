class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = []
        res = 0
        for i in range(len(heights)):
            start = i
            while stack and stack[-1][1] > heights[i]:
                index, height = stack.pop()
                res = max(res, (i - index) * height)
                start = index

            stack.append([start, heights[i]])
        
        # the leftover [index, height]s in the stack extend from the start index until the end of the histogram
        while stack:
            index, height = stack.pop()
            res = max(res, (len(heights) - index) * height)
        
        return res