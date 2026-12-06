class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        visited=set()

        def dfs(i,j,k=0):
            if k==len(word):
                return True
            if i>=m or i<0 or j>=n or j<0 or board[i][j]!=word[k] or (i,j) in visited:
                return False
            
            visited.add((i,j))
            found=(dfs(i+1,j,k+1) or dfs(i-1,j,k+1) or dfs(i,j+1,k+1) or dfs(i,j-1,k+1))
            visited.remove((i,j))

            return found

        m,n=len(board),len(board[0])
        for i in range(m):
            for j in range(n):
                if dfs(i,j):
                    return True
        return False