class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        seen=set(nums)
        max_count=0
        lst=[]
        for x in nums:
            if x-1 not in seen:
                lst.append(x)
        
        for x in lst:
            count=0
            k=x
            while k in seen:
                count+=1
                k+=1
            max_count=max(max_count,count)
        return max_count