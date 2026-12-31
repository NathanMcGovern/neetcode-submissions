class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = collections.defaultdict(set)
        cols = collections.defaultdict(set)
        squares = collections.defaultdict(set)

        for r in range(9):
            for c in range(9):
                if board[r][c] == '.':
                    continue
                if board[r][c] in rows[r] or board[r][c] in cols[c] or board[r][c] in squares[(r//3,c//3)]:
                    return False
                else:
                    rows[r].add(board[r][c])
                    cols[c].add(board[r][c])
                    squares[(r//3,c//3)].add(board[r][c])

        return True


        
        
        
        # # check rows
        # for n in board:
        #     seen = set()
        #     for i in range(len(n)):
        #         if n[i].isdigit() and (n[i] in seen or int(n[i]) > 9 or int(n[i]) < 0):
        #             print("rows")
        #             return False
        #         else:
        #             seen.add(n[i])

        # # check cols
        # for i in range(len(board)):
        #     seen = set()
        #     for n in board:
        #         if n[i].isdigit() and (n[i] in seen or int(n[i]) > 9 or int(n[i]) < 0):
        #             print("cols violation")
        #             return False
        #         else:
        #             seen.add(n[i])

        # #check sections
        # # iterate through each 3x3 grid usi9ng two for loops to check rows/cols and add to a set

        # j, k = 0, 0
        
        # for i in range(3):
        #     seen = set()
        #     # rows
        #     for row in range(k, k+3):
        #         for col in range(j, j+3):
        #             if board[row][col].isdigit() and (board[row][col] in seen or int(board[row][col]) > 9 or int(board[row][col]) < 0):
        #                 return False
        #             else:
        #                 seen.add(board[row][col])

        #     j += 3
        #     k += 3

        # return True


        # [".",".",".",".","5",".",".","1","."],
        # [".","4",".","3",".",".",".",".","."],
        # [".",".",".",".",".","3",".",".","1"],

        # ["8",".",".",".",".",".",".","2","."],
        # [".",".","2",".","7",".",".",".","."],
        # [".","1","5",".",".",".",".",".","."],

        # [".",".",".",".",".","2",".",".","."],
        # [".","2",".","9",".",".",".",".","."],
        # [".",".","4",".",".",".",".",".","."]