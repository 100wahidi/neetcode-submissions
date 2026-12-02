# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        balanced=True
        # Optimal Button Up
        def DFS(node):
            nonlocal balanced
            if not node:
                return 0
            # Button Logic
            a = DFS(node.left)
            b = DFS(node.right)
            if abs(a-b)>1:
                balanced=False

            # Recursion
            return 1 + max(a, b)
        DFS(root)
        return balanced
        