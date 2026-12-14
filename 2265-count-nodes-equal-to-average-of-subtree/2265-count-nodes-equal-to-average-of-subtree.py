class Solution:
    def dfs(self,root):
        if root is None:
            return (0,0)

        ls,lc=self.dfs(root.left)
        rs,rc=self.dfs(root.right)

        s=ls+rs+root.val
        c=lc+rc+1

        if s//c==root.val:
            self.ans+=1

        return (s,c)

    def averageOfSubtree(self, root: TreeNode) -> int:
        self.ans=0
        self.dfs(root)
        return self.ans