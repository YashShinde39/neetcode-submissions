# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseKGroup(self, head: ListNode | None, k: int) -> ListNode | None:
        references={}
        temp=head; i=1
        while temp:
            references[i]=temp
            temp=temp.next
            i+=1
        
        if k>len(references):
            return head

        l,r=1,k
        prevLast=None

        while r<=len(references):
            references[l].next=references.get(r+1)
            prev=references[l]
            for i in range(1,k):
                references[l+i].next=prev
                prev=references[l+i]
            
            if prevLast:
                prevLast.next=references[r]
            
            prevLast=references[l]
            l+=k; r+=k
        
        return references[k]