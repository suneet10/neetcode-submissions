class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:

        q1 = []
        count = 1
        
        for i in range(len(grid)):
            for j in range(len(grid[0])):

                if grid[i][j] == 0:
                    q1.append([i,j])


        while q1 != []:

            q2 = []

            for k in q1:

                i = k[0]
                j = k[1]

                if i > 0 and grid[i-1][j] == 2147483647:
                    q2.append([i-1,j])
                    grid[i-1][j] = count
                if i < len(grid)-1 and grid[i+1][j] == 2147483647:
                    q2.append([i+1,j])
                    grid[i+1][j] = count
                if j > 0 and grid[i][j-1] == 2147483647:
                    q2.append([i,j-1])
                    grid[i][j-1] = count
                if j < len(grid[0])-1 and grid[i][j+1] == 2147483647:
                    q2.append([i,j+1])
                    grid[i][j+1] = count

            q1 = q2
            count += 1


                


