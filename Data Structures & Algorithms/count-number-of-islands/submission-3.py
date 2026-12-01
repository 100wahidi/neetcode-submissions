class Solution:
    
    def numIslands(self, grid: List[List[str]]) -> int:
      
        IJ=set()
        def SearchGrid(i, j):
            if i>=len(grid[0]) or j>=len(grid) or i<0 or j<0:
                return 0
            if (i, j) in IJ or grid[j][i]=="0":
                return 0

            IJ.add((i, j))
            
            SearchGrid(i+1, j)
            SearchGrid(i, j+1)
            SearchGrid(i-1, j)
            SearchGrid(i, j-1)
        count=0
        for i in range(len(grid[0])):
            for j in range(len(grid)):
                if (i, j) in IJ or grid[j][i]=="0":
                    continue
                SearchGrid(i, j)
                count+=1
        
        return count


        