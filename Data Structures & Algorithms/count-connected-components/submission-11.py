class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        # DFS on Graphs 

        H = {}
        for x, y in edges:
            # pos and target both mapped for visited algorithm
            H[x]=H.get(x, [])+[y]
            H[y]=H.get(y, [])+[x]
        
        # to 
        Visited={}
        def Dfs(node):
            for nei in H[node]:
                if nei not in Visited:
                    Visited[nei]=1
                    Dfs(nei)
        
        Components = 0
        # go through all the points: is one is fisited in a dfs
        # it is connected don't count 
        # for this we should map both H[x].appen(y) and H[y].append(x)
        for point in range(n):
            if point not in H:
                H[point]=[]
            if point not in Visited:
                Visited[point]=1
                Dfs(point)
                Components+=1

        return Components







        