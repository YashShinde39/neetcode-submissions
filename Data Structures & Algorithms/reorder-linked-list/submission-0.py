# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        references={}
        temp=head
        i=0
        while temp:
            references[i]=temp
            i+=1
            temp=temp.next
        n=len(references)
        vals=list(references.values())
        lst=vals[n//2:]
        for i in range(n//2):
            temp=lst.pop()
            temp.next=references[i].next
            references[i].next=temp
        
        references[n//2].next=None