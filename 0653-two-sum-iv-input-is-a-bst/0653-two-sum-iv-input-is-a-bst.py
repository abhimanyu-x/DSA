# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def pre(self,root,a):
        if root is None:
            return
        a.append(root.val)
        self.pre(root.left,a)
        self.pre(root.right,a)
    def findTarget(self, root: Optional[TreeNode], k: int) -> bool:
        a=[]
        self.pre(root,a)
        x=set()
        for i in a:
            if k-i in x:
                return True
            x.add(i)

        return False
        
