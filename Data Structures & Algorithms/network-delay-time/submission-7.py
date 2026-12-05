class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        H = {}
        for i, (x, y, z) in enumerate(times):
            H[x]=H.get(x, [])
            H[x].append([z,y])
            H[y]=H.get(y, [])
        
        D = {}
        def DFS(node, Time):
            if node in D and Time>=D[node]:
                return 
            D[node]=Time
            for T, P in H[node]:
                DFS(P, T+Time)
        

        DFS(k, 0)
        if len(D)<n:
            return -1
        else:
            return max(D.values())
     
        


        