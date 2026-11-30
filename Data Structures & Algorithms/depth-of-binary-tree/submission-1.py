# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        # Breadth for search
        Count=0
        MDepth=0
        if not root:
            return 0
        stack = [[Count, root]]
        while stack:
            print(stack)
            Count, node = stack.pop()
            MDepth = max(Count, MDepth)
            if node.left:
                print(node.left.val)
                stack.append([Count+1, node.left])
            if node.right:
                stack.append([Count+1, node.right])

        return MDepth+1
        