# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        def dfs(node, curMaxVal):
            if not node:
                return 0

            left = dfs(node.left, max(node.val, curMaxVal))
            right = dfs(node.right, max(node.val, curMaxVal))
            total = left + right

            if node.val >= curMaxVal:
                total += 1
                
            return total

        return dfs(root, float("-inf"))