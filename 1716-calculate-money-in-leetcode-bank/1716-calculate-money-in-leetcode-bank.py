class Solution:
    def totalMoney(self, n: int) -> int:
        s=0
        days=0
        for i in range(1,n//7+2):
            if days==n:
                break
            for j in range(i,i+min(7,n-days)):
                s+=j
                days+=1 

        return s       
