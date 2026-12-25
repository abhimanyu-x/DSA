# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def tree(self,a):
        if not a:
            return None
        mid=len(a)//2
        root=TreeNode(a[mid])
        root.left=self.tree(a[:mid])
        root.right=self.tree(a[mid+1::])
        return root
    def sortedArrayToBST(self, nums: list[int]) -> TreeNode | None:
        return self.tree(nums)