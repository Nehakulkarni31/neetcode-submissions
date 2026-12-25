class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        
        for i in range(9):
            row_set = set()
            for j in range(9):
                if board[i][j]!='.':
                    if board[i][j] in row_set:
                        return False
                    row_set.add(board[i][j])

        for i in range(9):
            col_set = set()
            for j in range(9):
                if board[j][i]!='.':
                    if board[j][i] in col_set:
                        return False
                    col_set.add(board[j][i])

        for box_row in range(3):
            for box_col in range(3):
                box_set = set()

                for i in range(3):
                    for j in range(3):
                        row = box_row * 3 + i
                        col = box_col * 3 + j

                        if board[row][col]!='.':
                            if board[row][col] in box_set:
                                return False
                            box_set.add(board[row][col])

        return True
        