# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
from math import gcd
class Solution:
    def insertGreatestCommonDivisors(self, head: Optional[ListNode]) -> Optional[ListNode]:
        curr=head
        k=[]
        while curr is not None:
            k.append(curr.val)
            curr=curr.next
        
        a=[]
        for i in range(len(k)-1):
            x=gcd(k[i],k[i+1])
            a.extend([k[i],x])
        a.append(k[-1])

        dummy=ListNode(0)
        temp=dummy
        for i in a:
            temp.next=ListNode(i)
            temp=temp.next
        
        return dummy.next