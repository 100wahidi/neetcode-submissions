# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        # go with max value
        Ct=0
        if not root:
            return 0
        def DFS(node, maxVal):
            nonlocal Ct
            if not node:
                return 0

            if node.val>=maxVal:
                Ct+=1
            maxVal = max(maxVal, node.val)
            DFS(node.left, maxVal)
            DFS(node.right, maxVal)
        DFS(root, root.val)
        return Ct
        