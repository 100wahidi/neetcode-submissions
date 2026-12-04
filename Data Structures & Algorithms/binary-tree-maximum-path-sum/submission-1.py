# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        # bruthe force 









        # max height
        Sum = -1000
        def getMax(node):
            nonlocal Sum
            if not node:
                return 0
            a = max(0,getMax(node.left))
            b = max(0,getMax(node.right))
            print(node.val, b)

            Sum = max( Sum, node.val+ a+ b)
            return node.val + max(a, b)

        getMax(root) 
        print(getMax(root.right))
        return Sum

        

        
        