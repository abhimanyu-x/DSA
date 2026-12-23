# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def getDecimalValue(self, head: ListNode | None) -> int:
        curr=head
        k=[]
        while curr is not None:
            k.append(curr.val)
            curr=curr.next
        x="".join(map(str,k))
        return int(x,2)