# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        def DFS(node):

            if not node:
                return True
            print(node.val)
            if node.right or node.left:
                node.right, node.left=node.left, node.right

            return DFS(node.left) and DFS(node.right)
        res=DFS(root)
        return root

        
        