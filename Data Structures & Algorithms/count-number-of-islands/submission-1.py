from collections import deque
class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        m,n=len(grid),len(grid[0])
        visited=set()
        count=0
        
        def bfs(i,j):
            queue=deque([(i,j)])
            visited.add((i,j))
            while queue:
                i,j=queue.popleft()
                for (a,b) in [(i+1,j),(i-1,j),(i,j+1),(i,j-1)]:
                    if a in range(m) and b in range(n) and grid[a][b]=='1' and (a,b) not in visited:
                        queue.append((a,b))
                        visited.add((a,b))
            
        
        for i in range(m):
            for j in range(n):
                if grid[i][j]=='1' and (i,j) not in visited:
                    count+=1
                    bfs(i,j)
        return count