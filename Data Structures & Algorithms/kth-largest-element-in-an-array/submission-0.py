import heapq
class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        heap=[]
        for x in nums:
            heapq.heappush(heap,-x)
        
        val=None
        for i in range(k):
            val=-heapq.heappop(heap)
        
        return val