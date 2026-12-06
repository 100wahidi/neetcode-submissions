class Solution:
    def findCircleNum(self, isConnected: List[List[int]]) -> int:
        # Graphs Counting
        # mapping cities
        H = {}
        for i in range(len(isConnected)):
            for j in range(len(isConnected[i])):
                z=isConnected[i][j]
                if i!=j and z==1:
                    H[i] = H.get(i, []) + [j]
                else:
                    H[i] = H.get(i, [])
        
        visited = set()
        # walk through cities to detect privinces by adding cities to visited
        def DFS(node):
            if node not in H or H[node]==[]:
                return 
            visited.add(node)
            for c in H[node]:
                if c not in visited:
                    DFS(c)

        count = 0

        for city in H:
            # if a city is seen in another province : not count 
            # one city maps all 
            if city not in visited:
                DFS(city)
                count+=1

        return count


        