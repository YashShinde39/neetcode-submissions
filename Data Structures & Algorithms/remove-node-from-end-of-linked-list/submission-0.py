# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        references={}
        temp=head
        i=0
        while temp:
            references[i]=temp
            temp=temp.next
            i+=1
        l=len(references)

        toRemove=l-n
        if toRemove==0:
            head=references[toRemove].next
            references[toRemove].next=None
            return head
        references[toRemove-1].next=references[toRemove].next
        references[toRemove].next=None
        return head