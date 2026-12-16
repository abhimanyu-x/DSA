class Solution:
    def countDigits(self, num: int) -> int:
        c=0
        t=num
        while t!=0:
            d=t%10
            if num%d==0:
                c+=1
            t=t//10
        return c