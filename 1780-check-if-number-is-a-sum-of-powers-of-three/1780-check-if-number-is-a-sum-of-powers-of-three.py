class Solution:
    def base3(self,n,k):
        if n==0:
            return "0"
        while n!=0:
            d=n%3
            k+=str(d)
            n=n//3
        return k[::-1]
    def checkPowersOfThree(self, n: int) -> bool:
        k=""
        k=self.base3(n,k)
        for i in k:
            if i!="1" and i!="0":
                return False
        
        return True