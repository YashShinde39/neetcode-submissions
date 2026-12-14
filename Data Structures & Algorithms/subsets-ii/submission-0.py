class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort(); n=len(nums)
        lst=[]; seen=set()
        def dfs(i, arr):
            if i==n:
                if tuple(arr) not in seen:
                    seen.add(tuple(arr))
                    lst.append(arr)
                return
            
            dfs(i+1,arr)
            dfs(i+1,arr+[nums[i]])
        
        dfs(0,[])
        return lst