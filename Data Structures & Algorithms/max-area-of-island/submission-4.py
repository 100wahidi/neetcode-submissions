class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        # Readability and Clarity
        MaxIsland=0
        Surface=0
        Points=set()
        def MappingIsland(i, j):
            nonlocal Surface
            if i<0 or j<0 or i>=len(grid) or j>=len(grid[0]):
                return 0
            if (i, j) in Points or grid[i][j]==0:
                return 0
            Surface+=1
            Points.add((i, j))
            MappingIsland(i, j+1)
            MappingIsland(i+1, j)
            MappingIsland(i, j-1)
            MappingIsland(i-1, j)
        
        for p in range(len(grid)):

            for q in range(len(grid[0])):
                Surface=0
                if (p, q) in Points or grid[p][q]==0:
                    continue
                MappingIsland(p, q)
                MaxIsland=max(MaxIsland, Surface)

        return MaxIsland



                

            


            

        