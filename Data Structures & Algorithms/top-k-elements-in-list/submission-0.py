from collections import Counter
import heapq
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        heap=[]
        group=Counter(nums)
        for key,val in group.items():
            heapq.heappush(heap,(-val,key))
        answer=[]
        for i in range(k):
            answer.append(heapq.heappop(heap)[1])
        return answer