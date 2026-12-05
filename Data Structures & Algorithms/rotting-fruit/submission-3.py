class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:

        q1 = []
        count = 0
        
        for i in range(len(grid)):
            for j in range(len(grid[0])):

                if grid[i][j] == 2:
                    q1.append([i,j])

        while q1 != []:
            q2 = []

            for k in q1:
                i = k[0]
                j = k[1]

                if i > 0 and grid[i-1][j] == 1:
                    q2.append([i-1,j])
                    grid[i-1][j] = 2
                if i < len(grid)-1 and grid[i+1][j] == 1:
                    q2.append([i+1,j])
                    grid[i+1][j] = 2
                if j > 0 and grid[i][j-1] == 1:
                    q2.append([i,j-1])
                    grid[i][j-1] = 2
                if j < len(grid[0])-1 and grid[i][j+1] == 1:
                    q2.append([i,j+1])
                    grid[i][j+1] = 2

            count += 1
            print(grid,q1,q2)
            q1 = q2

        for i in range(len(grid)):
            for j in range(len(grid[0])):

                if grid[i][j] == 1:
                    return -1

        if count == 0:
            return count

        return count-1            
