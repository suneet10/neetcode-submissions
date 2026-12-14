class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        
        def trav(r,c):

            grid[r][c] = 1

            if r > 0 and grid[r-1][c] == '1':
                trav(r-1,c)
            if r < len(grid)-1 and grid[r+1][c] == '1':
                trav(r+1,c)
            if c > 0 and grid[r][c-1] == '1':
                trav(r,c-1)
            if c < len(grid[0])-1 and grid[r][c+1] == '1':
                trav(r,c+1)

        count = 0

        for i in range(len(grid)):
            for j in range(len(grid[0])):

                if grid[i][j] == '1':
                    count += 1
                    trav(i,j)

        return count