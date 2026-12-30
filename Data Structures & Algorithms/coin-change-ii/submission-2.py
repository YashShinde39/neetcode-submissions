from collections import defaultdict
class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        memo=defaultdict(int)
        n=len(coins)

        def dfs(i,curr):
            if i>=n or curr>amount:
                return 0
            if curr==amount:
                return 1
            if (i,curr) not in memo:
                memo[(i,curr)]=dfs(i,curr+coins[i])+dfs(i+1,curr)
            return memo[(i,curr)]
        
        return dfs(0,0)