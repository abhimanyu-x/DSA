# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNodes(self, head: ListNode | None) -> ListNode | None:
        curr=head
        k=[]
        while curr is not None:
            k.append(curr.val)
            curr=curr.next
        maxi=k[0]
        a=[]
        maxi=k[-1]
        for i in k[::-1]:
            if i>=maxi:
                a.append(i)
                maxi=i
        dummy=ListNode(0)
        temp=dummy
        for i in a[::-1]:
            temp.next=ListNode(i)
            temp=temp.next
        
        return dummy.next
            