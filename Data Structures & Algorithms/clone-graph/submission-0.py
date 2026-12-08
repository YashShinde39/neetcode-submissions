"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""
from collections import deque
class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None
        group={}
        visited=set()
        queue=deque([node])
        group[node]=Node(node.val,[])
        while queue:
            curr=queue.popleft()
            for x in curr.neighbors:
                if x not in group:
                    group[x]=Node(x.val,[])
                    queue.append(x)
                group[curr].neighbors.append(group[x])
        return group[node]