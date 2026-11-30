# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    MAX=0
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        def MaxDepth(node):
            if not node:
                return 0
            return 1+max(MaxDepth(node.left), MaxDepth(node.right))

        def diameter(node):
            if not node:
                return 0
            self.MAX=max(self.MAX,MaxDepth(node.left)+MaxDepth(node.right))
            diameter(node.left)
            diameter(node.right)
        diameter(root)
        return self.MAX


        
        