class Solution:
    def maxContainers(self, n: int, w: int, maxWeight: int) -> int:
        m=0
        k=0
        for i in range(1,n**2+1):
            if w*i<=maxWeight and w*i>m:
                m=w*i
                k=i

        return k