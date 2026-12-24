from math import isqrt
class Solution:
    def countTriples(self, n: int) -> int:
        c=0
        for i in range(1,n+1):
            for j in range(1,n+1):
                k=isqrt(i**2+j**2)
                if k*k==i*i+j*j and k<=n:
                    c+=1
        
        return c