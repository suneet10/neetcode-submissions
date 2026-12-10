class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        
        def check(r,c,visited):

            p = False
            a = False

            visited[r][c] = 1

            if r == 0 or c == 0:
                p = True
            
            if r == len(heights)-1 or c == len(heights[0])-1:
                a = True

            if r > 0 and heights[r][c] >= heights[r-1][c] and visited[r-1][c] != 1:
                np,na = check(r-1,c,visited)
                if np:
                    p = np
                if na:
                    a = na

            if r < len(heights)-1 and heights[r][c] >= heights[r+1][c] and visited[r+1][c] != 1:
                np,na = check(r+1,c,visited)
                if np:
                    p = np
                if na:
                    a = na

            if c > 0 and heights[r][c] >= heights[r][c-1] and visited[r][c-1] != 1:
                np,na = check(r,c-1,visited)
                if np:
                    p = np
                if na:
                    a = na

            if c < len(heights[0])-1 and heights[r][c] >= heights[r][c+1] and visited[r][c+1] != 1:
                np,na = check(r,c+1,visited)
                if np:
                    p = np
                if na:
                    a = na

            return p,a

        ans = []

        for i in range(len(heights)):
            for j in range(len(heights[0])):

                visited = [[0] * len(heights[0]) for _ in range(len(heights))]
                p,a = check(i,j,visited)

                if p and a:
                    ans.append([i,j])

        return ans
