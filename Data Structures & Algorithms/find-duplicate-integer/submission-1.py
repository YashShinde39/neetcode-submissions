class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        prev=None
        nums.sort()
        for x in nums:
            if x==prev:
                return x
            prev=x