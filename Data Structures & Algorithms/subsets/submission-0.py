class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        lst=[]

        def recurse(i,arr=[]):
            if i==len(nums):
                lst.append(arr)
                return
            recurse(i+1,arr)
            recurse(i+1,arr+[nums[i]])
        recurse(0)
        return lst