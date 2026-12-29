# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def lol(self,root,a):
        if root is None:
            return 
        a.append(root.val)
        self.lol(root.left,a)
        self.lol(root.right,a)
    def getAllElements(self, root1: TreeNode | None, root2: TreeNode | None) -> list[int]:
        a=[]
        b=[]
        self.lol(root1,a)
        self.lol(root2,b)
        return sorted(a+b)