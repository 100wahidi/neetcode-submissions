# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        # Bottom Up
        def DFS(node):
            if not node:
                return 0
            # max of left from Bottom
            a = DFS(node.left)
            # max depth of right from bottom
            b = DFS(node.right)
            # combine the left and right and +1 for the currecent father node
            return 1+max(a, b)
        return DFS(root)
        