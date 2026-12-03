# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        references={}
        temp=head; i=0
        while temp:
            references[i]=temp
            temp=temp.next
            i+=1
        n=len(references)
        if n==0:
            return None
        for i in range(n-1,0,-1):
            references[i].next=references[i-1]
        references[0].next=None
        return references[n-1]