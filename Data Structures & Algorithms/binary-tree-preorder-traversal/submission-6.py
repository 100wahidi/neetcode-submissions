# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def preorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        # preorder Traversal Tree
        Traversed = []
        def TraversalTree(node):
            nonlocal Traversed
            # limit condition
            if not node:
                return None
            # process 
            Traversed.append(node.val)
            # visit left
            TraversalTree(node.left)
            # visit right
            TraversalTree(node.right)

        TraversalTree(root)
        return Traversed
