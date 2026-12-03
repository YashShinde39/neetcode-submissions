from collections import Counter
import heapq
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        heap=[]
        count=Counter(nums)
        for key,val in count.items():
            heapq.heappush(heap,(-val,key))
        answer=[]
        for i in range(k):
            answer.append(heapq.heappop(heap)[1])
        return answer