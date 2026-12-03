class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prod=1
        count=Counter(nums)
        if count[0]>1:
            return [0]*len(nums)
        total_prod=math.prod(nums)
        result=[0]*len(nums)
        for i in range(len(result)):
            if nums[i]==0:
                result[i]=math.prod(nums[:i]+nums[i+1:])
            else:
                result[i]=total_prod//nums[i]
        return result