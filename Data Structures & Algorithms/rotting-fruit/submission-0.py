class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        queue=deque([])
        count=0
        m,n=len(grid), len(grid[0])
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j]==2:
                    queue.append((i,j))
                elif grid[i][j]==1:
                    count+=1
        
        time=0
        arr=[[1,0],[-1,0],[0,1],[0,-1]]
        while queue and count>0:
            time+=1; k=len(queue)
            for i in range(k):
                a,b=queue.popleft()
                for x,y in arr:
                    if 0<=a+x<m and 0<=b+y<n and grid[a+x][b+y]==1:
                        grid[a+x][b+y]=2
                        count-=1
                        queue.append((a+x,b+y))
                        
        return time if count==0 else -1