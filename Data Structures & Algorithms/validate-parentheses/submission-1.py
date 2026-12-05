class Solution:
    def isValid(self, s: str) -> bool:
        stack=[]
        group={')':'(','}':'{',']':'['}
        for x in s:
            if x in '({[':
                stack.append(x)
            else:
                if stack and stack[-1]==group[x]:
                    stack.pop()
                else:
                    return False
        return False if stack else True