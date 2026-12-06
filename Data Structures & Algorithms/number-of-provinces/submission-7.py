class Solution:
    def findCircleNum(self, isConnected: List[List[int]]) -> int:
        H = {}
        print(isConnected)
        for i in range(len(isConnected)):
            for j in range(len(isConnected[i])):
                z=isConnected[i][j]
                if i!=j and z==1:
                    H[i] = H.get(i, []) + [j]
                else:
                    H[i] = H.get(i, [])

        visited = set()
        def DFS(node):
            if node not in H or H[node]==[]:
                return 
            visited.add(node)
            for c in H[node]:
                if c not in visited:
                    DFS(c)
        count = 0
        for city in H:
            if city not in visited:
                DFS(city)
                count+=1

        return count


        