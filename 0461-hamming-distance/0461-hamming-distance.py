class Solution:
    def hammingDistance(self, x: int, y: int) -> int:
        xb=bin(x)[2:]
        yb=bin(y)[2:]

        n=max(len(xb),len(yb))
        xb=xb.zfill(n)
        yb=yb.zfill(n)

        c=0
        for i in range(n):
            if xb[i]!=yb[i]:
                c+=1

        return c