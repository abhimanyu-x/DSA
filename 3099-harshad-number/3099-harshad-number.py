class Solution:
    def sumOfTheDigitsOfHarshadNumber(self, x: int) -> int:
        s=0
        t=x
        while t!=0:
            d=t%10
            s+=d
            t=t//10
        
        if x%s==0:
            return s
        else:
            return -1