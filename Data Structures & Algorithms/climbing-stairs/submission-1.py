class Solution:
    def climbStairs(self, n: int) -> int:
        count=0
        memo={}

        def climb(i):
            nonlocal count
            if i==n:
                return 1
            if i>n:
                return 0
            if i not in memo:
                memo[i]=climb(i+1)+climb(i+2)
            
            return memo[i]
        
        return climb(0)