# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def ino(self,root,a):
        if root is None:
            return
        self.ino(root.left,a)
        a.append(root.val)
        self.ino(root.right,a)
    def convert(self,a):
        if not a:
            return None
        
        mid=len(a)//2
        root=TreeNode(a[mid])

        root.left=self.convert(a[:mid])
        root.right=self.convert(a[mid+1::])
        return root
    def balanceBST(self, root: TreeNode | None) -> TreeNode | None:
        a=[]
        self.ino(root,a)
        return self.convert(a)