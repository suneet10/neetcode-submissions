class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        
        def trav(i,j):
            grid[i][j] = "0"
            if i > 0 and grid[i-1][j] == "1":
                trav(i-1,j)
            if i < len(grid)-1 and grid[i+1][j] == "1":
                trav(i+1,j)
            if j > 0 and grid[i][j-1] == "1":
                trav(i,j-1)
            if j < len(grid[0])-1 and grid[i][j+1] == "1":
                trav(i,j+1)
        
        count = 0
        
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == "1":
                    count += 1
                    trav(i,j)

        return count
            