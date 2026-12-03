from collections import Counter
import numpy as np
class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        board=np.array(board)
        for i in range(len(board)):
            row=Counter(x for x in board[i,:] if x!='.')
            if any(val>1 for val in row.values()):
                return False
        for j in range(len(board[0])):
            col=Counter(x for x in board[:,j] if x!='.')
            if any(val>1 for val in col.values()):
                return False
        def check(i,j):
            seen=set()
            for a in range(i,i+3):
                for b in range(j,j+3):
                    if board[a][b] in seen:
                        return False
                    if board[a][b]!='.':
                        seen.add(board[a][b])
            return True
        for i in [0,3,6]:
            for j in [0,3,6]:
                flag=check(i,j)
                if flag==False:
                    return False
        return True