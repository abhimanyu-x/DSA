class Solution:
    def countSymmetricIntegers(self, low: int, high: int) -> int:
        c=0
        for i in range(low,high+1):
            k=str(i)
            if len(k)%2==0:
                if sum(list(map(int,k[:len(k)//2])))==sum(list(map(int,k[len(k)//2::]))):
                    c+=1
        
        return c