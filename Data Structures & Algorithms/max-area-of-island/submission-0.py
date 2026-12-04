class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        
        def trav(i,j,area):
            
            grid[i][j] = 0
            area += 1
            # print(i,j,area)

            if i > 0 and grid[i-1][j] == 1:
                area = trav(i-1,j,area)

            if i < len(grid)-1 and grid[i+1][j] == 1:
                area = trav(i+1,j,area)

            if j > 0 and grid[i][j-1] == 1:
                area = trav(i,j-1,area)

            if j < len(grid[0])-1 and grid[i][j+1] == 1:
                area = trav(i,j+1,area)

            return area

        m_area = 0

        for i in range(len(grid)):
            for j in range(len(grid[0])):

                if grid[i][j] == 1:
                    m_area = max(m_area,trav(i,j,0))
                    print(i,j,m_area)
            
        return m_area
