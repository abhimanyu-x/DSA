class Solution:
    def generateKey(self, num1: int, num2: int, num3: int) -> int:
        a=list(str(num1).zfill(4))
        b=list(str(num2).zfill(4))
        c=list(str(num3).zfill(4))

        k=""
        for i in range(4):
            k+=min(a[i],b[i],c[i])

        return int(k)