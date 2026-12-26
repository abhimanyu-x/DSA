# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def hehe(self,root,a):
        if root is None:
            return 
        self.hehe(root.left,a)
        a.append(root.val)
        self.hehe(root.right,a)
    def kthSmallest(self, root: TreeNode | None, k: int) -> int:
        a=[]
        self.hehe(root,a)
        return a[k-1]