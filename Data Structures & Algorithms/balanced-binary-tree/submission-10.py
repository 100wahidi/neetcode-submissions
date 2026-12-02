# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        def DFS(node):
            if not node:
                return True
            if abs(self.MaxDepth(node.left)-self.MaxDepth(node.right))>1:
                return False
            return DFS(node.right) and DFS(node.left)

        return DFS(root)




    def MaxDepth(self, node: Optional[TreeNode]):
        if not node:
            return 0
        return 1+ max(self.MaxDepth(node.left), self.MaxDepth(node.right))
        