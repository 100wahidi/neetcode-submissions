# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        heap = [float("infinity")]
        if root:
            heapq.heappush(heap, -root.val)
        else:
            return 0
        Ct = 0
        def DFS(node, heap):
            nonlocal Ct
            if not node:
                return 0
            if heap and node.val>=-heap[0]:
                heapq.heappush(heap, -node.val)
                Ct+=1
            DFS(node.left, heap)
            DFS(node.right, heap)
            if node.val>=-heap[0]:
                heapq.heappop(heap)
        
        DFS(root, heap)
        return Ct



        