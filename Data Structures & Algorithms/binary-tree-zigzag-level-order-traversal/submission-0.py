# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def zigzagLevelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        BFS = deque()
        notmal = True
        Res =  []
        if root:
            BFS.append(root)
        else:
            return []
        normal = True
        
        while(BFS):
            Vals = deque()

            for n in range(len(BFS)):
                
                node=BFS.popleft()
                if not normal:
                    Vals.appendleft(node.val)
                else:
                    Vals.append(node.val)
                if node.left:
                    BFS.append(node.left)
                if node.right:
                    BFS.append(node.right)
            Res.append(list(Vals))
            normal = False if normal else True
        print(Res)

        return Res
        
        
            
            
        