class Solution:
    def removeZeros(self, n: int) -> int:
        k=list(str(n))
        while '0' in k:
            k.remove('0')
        
        return int("".join(k))