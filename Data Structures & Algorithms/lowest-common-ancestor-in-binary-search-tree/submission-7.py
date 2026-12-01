# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        def DFS(node):
            print(node.val)
            if max(p.val, q.val)<node.val:
                return DFS(node.left)
            if min(p.val, q.val)>node.val:
                return DFS(node.right)
            return node

        return DFS(root)
        