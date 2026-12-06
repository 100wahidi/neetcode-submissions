"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None
        visited={}
        def DFS(node, root):
            
            visited[node]=root
            for i, nei in enumerate(node.neighbors):
                if nei in visited:
                    root.neighbors.append(visited[nei])       
                else:
                    root.neighbors.append(Node(nei.val))
                if nei not in visited:
                    DFS(nei, root.neighbors[i])

        root = Node(node.val, [])
        DFS(node, root)
        return root
        