# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def sumNumbers(self, root: Optional[TreeNode]) -> int:
        total=0
        Sum=0
        def DFS(node, Sum):
            nonlocal total
            if not node:
                return 0

            Sum=Sum*10+node.val
            if not node.left and not node.right:
               total+=Sum
            print(Sum, node.val)
            DFS(node.left, Sum)
            DFS(node.right, Sum)
        DFS(root, Sum)
        return total

        