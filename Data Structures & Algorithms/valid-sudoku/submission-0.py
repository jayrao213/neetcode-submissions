class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for lst in board:
            check = set()
            for num in lst:
                if num in check:
                    return False
                elif num != '.':
                    check.add(num)

        for i in range(9):
            check = set()
            for j in range(9):
                if board[j][i] in check:
                    return False
                elif board[j][i] != '.':
                    check.add(board[j][i])

        for i in range(0, 9, 3):
            for j in range(0, 9, 3):
                check = set()
                for k in range(i, i + 3, 1):
                    for l in range(j, j + 3, 1):
                        if board[k][l] in check:
                            return False
                        elif board[k][l] != '.':
                            check.add(board[k][l])
        
        return True
                            