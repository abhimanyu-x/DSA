# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def dfs(self,root,a,k):
        if root is None:
            return 
        a.append(root.val)
        if root.left==None and root.right==None:
            k.append(a.copy())
        else:
            self.dfs(root.left,a,k)
            self.dfs(root.right,a,k)
        a.pop()
    def sumRootToLeaf(self, root: TreeNode | None) -> int:
        a=[]
        k=[]
        self.dfs(root,a,k)
        s=0
        for i in k:
            s+=int("".join(map(str,i)),2)
        
        return s