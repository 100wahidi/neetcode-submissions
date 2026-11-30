# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    diameter=0
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        diameter=0
        def DFS(node):
            nonlocal diameter
            if not node:
                return 0
            
            left = DFS(node.left)
            right = DFS(node.right)
            # diameter
            diameter=max(diameter, left+right)
            # max depth of node
            return 1+max(left, right)
        DFS(root)
        return diameter


        
        