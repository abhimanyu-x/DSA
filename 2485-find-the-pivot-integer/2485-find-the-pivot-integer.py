class Solution:
    def pivotInteger(self, n: int) -> int:
        tot=(n*(n+1))//2
        l=0
        r=0
        for i in range(1,n+1):
            l+=i
            r=tot-l+i
            if l==r:
                return i
        
        return -1