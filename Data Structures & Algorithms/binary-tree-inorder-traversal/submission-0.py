# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def inorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        Traversal=[]
        def InorderTree(node):
            nonlocal Traversal
            if not node:
                return False

            InorderTree(node.left)
            Traversal.append(node.val)
            InorderTree(node.right)
        
        InorderTree(root)
        return Traversal


            

        