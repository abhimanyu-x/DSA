class Solution:
    def prime(self,n):
        if n<2:
            return False
        for i in range(2,n):
            if n%i==0:
                return False
        return True
    def sumOfPrimesInRange(self, n: int) -> int:
        k=int(str(n)[::-1])
        s=0
        for i in range(min(n,k),max(n,k)+1):
            if self.prime(i):
                s+=i
        
        return s