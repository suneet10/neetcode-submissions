class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:

        ans = []
        
        rs = 0
        cs = 0
        re = len(matrix)
        ce = len(matrix[0])

        while rs < len(matrix) and cs < len(matrix[0]) :

            i,j = rs,cs

            while j<ce:
                if matrix[i][j] != None:
                    ans.append(matrix[i][j])
                    matrix[i][j] = None
                j += 1

            j -= 1
            i += 1

            while i < re:
                if matrix[i][j] != None:
                    ans.append(matrix[i][j])
                    matrix[i][j] = None
                i += 1

            i -= 1
            j -= 1

            while j >= cs:
                if matrix[i][j] != None:
                    ans.append(matrix[i][j])
                    matrix[i][j] = None
                j -= 1

            j += 1
            i -= 1

            while i > rs:
                if matrix[i][j] != None:
                    ans.append(matrix[i][j])
                    matrix[i][j] = None
                i -= 1

            i += 1
            j += 1

            rs += 1
            cs += 1
            re -= 1
            ce -= 1




        return ans    