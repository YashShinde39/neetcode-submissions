class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        curr=0
        max_sum=max(nums)
        for x in nums:
            if curr+x<=0:
                curr=0
            else:
                curr+=x
            max_sum=max(max_sum,curr)
        
        return max_sum if max(nums)>0 else max(nums)