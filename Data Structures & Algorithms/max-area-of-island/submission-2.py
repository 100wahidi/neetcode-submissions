class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        # Readability and Clarity
        maxision=0
        Points=set()
        count=0
        def MappingIsland(i, j):
            nonlocal count
            if i<0 or j<0 or i>=len(grid) or j>=len(grid[0]):
                return 0
            if (i, j) in Points or grid[i][j]==0:
                return 0
            count+=1
            Points.add((i, j))
            MappingIsland(i, j+1)
            MappingIsland(i+1, j)
            MappingIsland(i, j-1)
            MappingIsland(i-1, j)
        
        for p in range(len(grid)):

            for q in range(len(grid[0])):
                count=0
                if (p, q) in Points or grid[p][q]==0:
                    continue
                MappingIsland(p, q)
                maxision=max(maxision, count)

        return maxision



                

            


            

        