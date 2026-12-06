class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        # 
        H = {}
        for x, y in edges:
            H[x]=H.get(x, [])+[y]
            H[y]=H.get(y, [])+[x]
        
        print(H)
        Visited={}
        def Dfs(node):
            for nei in H[node]:
                if nei not in Visited:
                    Visited[nei]=1
                    Dfs(nei)
        
        Components = 0
        for point in range(n):
            if point not in H:
                H[point]=[]
            if point not in Visited:
                Visited[point]=1
                Dfs(point)
                Components+=1

        return Components







        