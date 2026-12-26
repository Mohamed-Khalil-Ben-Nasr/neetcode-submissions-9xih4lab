# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        def dfs(root):
            if not root:
                return [True, 0]
            
            leftBalanced, leftLength = dfs(root.left) 
            rightBalanced, rightLength = dfs(root.right)
            balanced = abs(leftLength - rightLength) <= 1 and leftBalanced and rightBalanced
            return [balanced, 1 + max(leftLength, rightLength)]
        
        res, length = dfs(root)
        return res
