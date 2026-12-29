class Solution:
    def minimumSum(self, num: int) -> int:
        c=sorted(str(num))
        a=int(c[0]+c[2])
        b=int(c[1]+c[3])
        return a+b