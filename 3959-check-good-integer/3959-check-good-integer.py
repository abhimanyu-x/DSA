class Solution:
    def checkGoodInteger(self, n: int) -> bool:
        ss=0
        ds=0
        while n!=0:
            d=n%10
            ss+=d**2
            ds+=d
            n=n//10
        if ss-ds>=50:
            return True
        else:
            return False