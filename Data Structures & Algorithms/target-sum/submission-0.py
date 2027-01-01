class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        memo={}
        n=len(nums)

        def dfs(i,curr):
            if i==n:
                if curr==target:
                    return 1
                else:
                    return 0
            if (i,curr) not in memo:
                memo[(i,curr)]=dfs(i+1,curr+nums[i])+dfs(i+1,curr-nums[i])
            
            return memo[(i,curr)]
            

        
        return dfs(0,0)