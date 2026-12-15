class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums)==1:
            return nums[0]
        elif len(nums)==0:
            return 0
        n=len(nums)-1

        def dfs(i):
            if i>=n:
                return 0
            if i not in memo:
                memo[i]=max(dfs(i+1),dfs(i+2)+nums[i])
            
            return memo[i]

        memo={}
        temp=nums
        nums=temp[1:]
        val1=dfs(0)
        
        memo={}
        nums=temp[:n+1]
        val2=dfs(0)

        return max(val1,val2)