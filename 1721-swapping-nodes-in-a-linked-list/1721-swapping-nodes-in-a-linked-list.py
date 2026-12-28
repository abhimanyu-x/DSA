# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def swapNodes(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        curr=head
        x=[]
        while curr is not None:
            x.append(curr.val)
            curr=curr.next
        
        x[k-1],x[-k]=x[-k],x[k-1]
        dummy=ListNode(0)
        temp=dummy
        for i in x:
            temp.next=ListNode(i)
            temp=temp.next
        
        return dummy.next