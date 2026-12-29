class Solution:
    def canJump(self, nums: List[int]) -> bool:
        n=len(nums)
        memo={}

        def dfs(i):
            if i>=n-1:
                return True
            if nums[i]==0:
                return False
            
            for j in range(nums[i],0,-1):
                if (i+j) not in memo:
                    memo[(i+j)]=dfs(i+j)
                if memo[(i+j)]:
                    return True
            
            return False
        
        return dfs(0)