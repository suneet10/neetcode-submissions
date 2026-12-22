class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        
        for i in range(9):
            dic = {}
            for j in range(9):
                if board[i][j] != '.' and board[i][j] in dic:
                    return False
                dic[board[i][j]] = 1

        for i in range(9):
            dic = {}
            for j in range(9):
                if board[j][i] != '.' and board[j][i] in dic:
                    return False
                dic[board[j][i]] = 1

        for i in [0,3,6]:
            for j in [0,3,6]:

                dic = {}
                x = 0
                while x < 3:
                    y = 0
                    while y < 3:
                        if board[i+x][j+y] != '.' and board[i+x][j+y] in dic:
                            return False
                        dic[board[i+x][j+y]] = 1
                        y += 1
                    x += 1


        return True