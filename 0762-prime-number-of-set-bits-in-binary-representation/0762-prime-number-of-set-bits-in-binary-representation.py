class Solution:
    def isprime(self,n):
        if n<2:
            return False
        for i in range(2,int(n**0.5)+1):
            if n%i==0:
                return False
        return True
    def countPrimeSetBits(self, left: int, right: int) -> int:
        c=0
        for i in range(left,right+1):
            x=i.bit_count()
            if self.isprime(x):
                c+=1
        
        return c