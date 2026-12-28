class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        coins.sort(reverse=True)
        min_no=float('inf')
        n=len(coins)
        memo={}

        def dfs(i, curr):
            if curr>amount or i>=n:
                return float('inf')
            if curr==amount:
                return 0
            if (i,curr) not in memo:
                memo[(i,curr)]=min(dfs(i,curr+coins[i])+1, dfs(i+1,curr))
            return memo[(i,curr)]
        
        result=dfs(0, 0)
        return result if result!=min_no else -1