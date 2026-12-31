class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        if len(digits) == 0:
            return []
        digitToChars = {}
        digitToChars['2'] = ['a','b','c']
        digitToChars['3'] = ['d', 'e', 'f']
        digitToChars['4'] = ['g', 'h', 'i']
        digitToChars['5'] = ['j', 'k', 'l']
        digitToChars['6'] = ['m', 'n', 'o']
        digitToChars['7'] = ['p', 'q', 'r', 's']
        digitToChars['8'] = ['t','u','v']
        digitToChars['9'] = ['w', 'x', 'y', 'z']
        
        res = []
        cur = []
        def dfs(i):
            if i == len(digits):
                res.append("".join(cur.copy()))
                return 
            
            for char in digitToChars[digits[i]]:
                cur.append(char)
                dfs(i+1)
                cur.pop()
            
            return
        
        dfs(0)
        return res