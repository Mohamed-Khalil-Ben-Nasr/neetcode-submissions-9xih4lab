class Solution:
    def dailyTemperatures(self, temps: List[int]) -> List[int]:
        stack = []
        res = []
        # monotonic stack
        for i in range(len(temps)-1, -1, -1):
            cur = temps[i]
            
            while stack and stack[-1][0] <= cur:
                stack.pop()
            
            if stack:
                res.append(stack[-1][1] - i)
            else:
                res.append(0)
            
            stack.append([cur, i])
        
        return res[::-1]

