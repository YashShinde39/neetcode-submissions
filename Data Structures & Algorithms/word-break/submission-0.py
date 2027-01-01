class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        memo={}

        def dfs(curr):
            if curr==s:
                return True
            for x in wordDict:
                if curr+x not in memo and s.startswith(curr+x):
                    memo[curr+x]=dfs(curr+x)
                if curr+x in memo and memo[curr+x]:
                    return True
            return False
        
        return dfs('')