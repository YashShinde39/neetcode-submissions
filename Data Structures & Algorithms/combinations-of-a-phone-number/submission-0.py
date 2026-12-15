class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        if not digits:
            return []
        mapping={'2':'abc', '3':'def', '4':'ghi', '5':'jkl', '6':'mno', '7':'pqrs', '8':'tuv', '9':'wxyz'}
        lst=[]; n=len(digits)
        def dfs(curr,i):
            if i==n:
                lst.append(''.join(curr))
                return
            dfs(curr+[mapping[digits[i]][0]], i+1)
            dfs(curr+[mapping[digits[i]][1]], i+1)
            dfs(curr+[mapping[digits[i]][2]], i+1)
            if len(mapping[digits[i]])==4:
                dfs(curr+[mapping[digits[i]][3]], i+1)
        dfs([],0)

        return lst