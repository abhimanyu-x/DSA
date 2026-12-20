class Solution:
    def sod(self,n):
        s=0
        while n!=0:
            d=n%10
            s+=d
            n=n//10
        return s
    def sumBase(self, n: int, k: int) -> int:
        a=""
        while n>0:
            d=n%k
            a+=str(d)
            n=n//k
        a=int(a)
        return self.sod(a)