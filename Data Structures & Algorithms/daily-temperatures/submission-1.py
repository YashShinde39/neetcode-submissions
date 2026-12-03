class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack=[]
        n=len(temperatures)
        res=[0]*n
        for i,t in enumerate(temperatures):
            while stack and stack[-1][1]<t:
                s_i,s_t=stack.pop()
                res[s_i]=i-s_i
            stack.append([i,t])
        return res
