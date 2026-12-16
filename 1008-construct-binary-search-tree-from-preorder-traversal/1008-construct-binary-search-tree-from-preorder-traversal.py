class Solution:
    def convert(self,a):
        if not a:
            return None

        root=TreeNode(a[0])

        i=1
        while i<len(a) and a[i]<a[0]:
            i+=1

        root.left=self.convert(a[1:i])
        root.right=self.convert(a[i:])

        return root

    def bstFromPreorder(self, preorder: list[int]) -> TreeNode | None:
        return self.convert(preorder)