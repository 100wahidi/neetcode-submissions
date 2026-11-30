# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        
        if not root:
            return False
        if root and root.val==subRoot.val:
            c = self.DFS(root, subRoot)
            if c:
                return c
        return self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)


    def DFS(self, node1, node2):
        if node1 is None  and node2 is None:
            return True
        if not (node1 and node2):
            return False
        if node1 and node2 and node1.val!=node2.val:
            return False
        return self.DFS(node1.left, node2.left) and self.DFS(node1.right, node2.right)
        