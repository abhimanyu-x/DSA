# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
from itertools import groupby
class Solution:
    def mergeNodes(self, head: ListNode | None) -> ListNode | None:
        curr=head
        k=[]
        while curr is not None:
            k.append(curr.val)
            curr=curr.next
        
        k.pop(0)
        k.pop()

        a=[list(g) for key,g in groupby(k,key=lambda x:x!=0) if key]

        s=[]
        for i in a:
            s.append(sum(i))
        
        dummy=ListNode(0)
        temp=dummy
        for i in s:
            temp.next=ListNode(i)
            temp=temp.next
        
        return dummy.next