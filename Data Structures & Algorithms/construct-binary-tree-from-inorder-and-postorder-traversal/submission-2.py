# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def buildTree(self, inorder: List[int], postorder: List[int]) -> Optional[TreeNode]:

        MapPos = {}
        for i in range(len(inorder)):
            MapPos[inorder[i]]=i
        x = TreeNode(-1)
        print(MapPos)
        def Build(A: List[int], B: List[int]):
            if B:
                root = TreeNode(B[-1])
                index = A.index(B[-1])
                if index<=len(A)-1:
                    root.left = Build(A[:index], B[:index])
                    root.right = Build(A[index+1:], B[index:-1])
                    return root

                return None
            else:
                return None
        
        return Build(inorder, postorder)







        

        





            
            
        