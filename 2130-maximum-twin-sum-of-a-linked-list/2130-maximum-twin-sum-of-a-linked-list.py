# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def pairSum(self, head: ListNode | None) -> int:
        k=[]
        curr=head
        while curr is not None:
            k.append(curr.val)
            curr=curr.next
        
        s=0
        for i in range(len(k)):
            s=max(k[i]+k[len(k)-i-1],s)
        
        return s