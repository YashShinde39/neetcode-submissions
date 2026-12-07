class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        lst=[]

        def comb(i,arr,curr):
            if curr==target:
                lst.append(arr)
                return
            if curr>target or i==len(nums):
                return
            comb(i+1,arr,curr)
            comb(i,arr+[nums[i]],curr+nums[i])
        
        comb(0,[],0)
        return lst