class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:

        rs,cs = 0,0
        re,ce = len(matrix)-1,len(matrix)-1
        
        while rs < re and cs < ce:

            for i in range(rs,re):
                #top-left to top-right
                temp = matrix[rs+i][ce]
                matrix[rs+i][ce] = matrix[rs][cs+i]
                
                #top-right to bottom-right
                temp2 = matrix[re][ce-i]
                matrix[re][ce-i] = temp

                #bottom-right to bottom-left
                temp = matrix[re-i][cs]
                matrix[re-i][cs] = temp2

                #bottom-left to top-left
                matrix[rs][cs+i] = temp

                print(matrix,i,rs)

            rs += 1
            cs += 1
            re -= 1
            ce -= 1