class Solution:
    def jump(self, nums: List[int]) -> int:
        if len(nums)==1:
            return 0
        min_val=float('inf')
        n=len(nums)
        memo={}

        def dfs(i,count):
            nonlocal min_val
            if i>=n-1:
                min_val=min(min_val,count)
                return True
            if nums[i]==0 or count+1>=min_val or count>=memo.get(i,float('inf')):
                return False
            
            memo[i]=count
            for j in range(nums[i],0,-1):
                dfs(i+j,count+1)
            
        
        dfs(0,0)
        return min_val