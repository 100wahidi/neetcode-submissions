# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def zigzagLevelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:

        if root:
            stack = [[0,root]]
        else:
            return []
        S = {}
        state =  stack[-1][0]
        while(stack):
            node=stack[0][1]
            state=stack[0][0]
            S[state]=S.get(state, [])
            S[state]+=[stack[0][1].val]
            if node.left:
                stack.append([state+1, node.left])  
            if node.right:
                stack.append([state+1, node.right])
            stack.pop(0)  
        
        Res = []
        for H, K in S.items():
            curr = []
            if H%2!=0:
                for i in range(len(K)-1, -1, -1):
                    curr.append(K[i])

                Res.append(curr)
            else:
                Res.append(K)
                

            
        print(S)
        return Res
            


            


        
        