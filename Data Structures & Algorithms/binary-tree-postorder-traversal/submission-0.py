# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def postorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        Traversal=[]
        def TraversalTree(node):
            nonlocal Traversal
            if not node:
                return False
            TraversalTree(node.left)
            TraversalTree(node.right)
            Traversal.append(node.val)

        TraversalTree(root)
        return Traversal

            
        