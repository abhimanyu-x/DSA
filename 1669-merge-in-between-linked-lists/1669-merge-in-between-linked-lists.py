# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeInBetween(self, list1: ListNode, a: int, b: int, list2: ListNode) -> ListNode:
        x=[]
        y=[]
        c1=list1
        c2=list2
        while c1 is not None:
            x.append(c1.val)
            c1=c1.next
        while c2 is not None:
            y.append(c2.val)
            c2=c2.next
        
        x[a:b+1]=y
        dummy=ListNode(0)
        temp=dummy
        for i in x:
            temp.next=ListNode(i)
            temp=temp.next
        
        return dummy.next
    