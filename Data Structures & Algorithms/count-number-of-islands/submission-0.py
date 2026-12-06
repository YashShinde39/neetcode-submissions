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
                l=len(queue)
                for k in range(l):
                    i,j=queue.popleft()
                    if i+1 in range(0,m) and j in range(0,n) and grid[i+1][j]=='1' and (i+1,j) not in visited:
                        queue.append((i+1,j))
                        visited.add((i+1,j))
                    if i-1 in range(0,m) and j in range(0,n) and grid[i-1][j]=='1' and (i-1,j) not in visited:
                        queue.append((i-1,j))
                        visited.add((i-1,j))
                    if i in range(0,m) and j+1 in range(0,n) and grid[i][j+1]=='1' and (i,j+1) not in visited:
                        queue.append((i,j+1))
                        visited.add((i,j+1))
                    if i in range(0,m) and j-1 in range(0,n) and grid[i][j-1]=='1' and (i,j-1) not in visited:
                        queue.append((i,j-1))
                        visited.add((i,j-1))
            
        
        for i in range(m):
            for j in range(n):
                if grid[i][j]=='1' and (i,j) not in visited:
                    count+=1
                    bfs(i,j)
        return count