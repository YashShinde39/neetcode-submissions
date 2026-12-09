class Solution:
    def rob(self, nums: list[int]) -> int:
        memo={}
        n=len(nums)

        def dfs(i):
            if i>=n:
                return 0 # we can collect no further money
            if i not in memo:
                memo[i]=max(dfs(i+1),nums[i]+dfs(i+2)) #rob i and collect best from i+2 onwards
            
            return memo[i]
        
        return dfs(0)