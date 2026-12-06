class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        visited=set()
        max_area=0
        area=0

        def dfs(i,j):
            nonlocal area
            if i>=m or i<0 or j>=n or j<0 or grid[i][j]!=1 or (i,j) in visited:
                return
            
            visited.add((i,j))
            area+=1
            dfs(i+1,j);dfs(i-1,j)
            dfs(i,j+1);dfs(i,j-1)
        
        m=len(grid);n=len(grid[0])
        for i in range(m):
            for j in range(n):
                if grid[i][j]==1 and (i,j) not in visited:
                    area=0
                    dfs(i,j)
                    max_area=max(area,max_area)
        return max_area