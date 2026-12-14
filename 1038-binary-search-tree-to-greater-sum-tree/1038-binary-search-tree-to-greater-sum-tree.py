# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def inor(self,root,a):
        if root is None:
            return 
        self.inor(root.left,a)
        a.append(root.val)
        self.inor(root.right,a)
    
    def update(self,root,k,c):
        if root is None:
            return c

        c=self.update(root.left,k,c)

        root.val=k[c]
        c+=1

        c=self.update(root.right,k,c)

        return c
    
    def bstToGst(self, root: TreeNode | None) -> TreeNode | None:
        a=[]
        self.inor(root,a)
        k=[]
        for i in range(len(a)):
            k.append(sum(a[i::]))
        
        self.update(root,k,0)
        return root