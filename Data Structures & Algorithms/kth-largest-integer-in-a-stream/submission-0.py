import heapq
from collections import deque
class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        heapq.heapify(nums)
        self.heap=nums
        self.const=k

    def add(self, val: int) -> int:
        heapq.heappush(self.heap,val)
        lst=deque([])
        while self.heap:
            lst.append(heapq.heappop(self.heap))
        
        var=lst[-self.const]
        for i in range(len(lst)):
            heapq.heappush(self.heap,lst.popleft())
        
        return var