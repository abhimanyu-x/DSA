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
    def rangeSumBST(self, root: TreeNode | None, low: int, high: int) -> int:
        a=[]
        s=0
        self.ino(root,a)
        for i in a:
            if i>=low and i<=high:
                s+=i
        
        return s
        