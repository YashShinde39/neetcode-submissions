import math
class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        heap=[]
        for x,y in points:
            dist=math.sqrt(x**2 + y**2)
            heapq.heappush(heap,(dist,[x,y]))
        
        lst=[]
        for i in range(k):
            point=heapq.heappop(heap)[1]
            lst.append(point)
        
        return lst