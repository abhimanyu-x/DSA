class Solution:
    def reorderedPowerOf2(self, n: int) -> bool:
        a=str(n)
        k="".join(sorted(a))
        for i in range(31):
            p=2**i
            x="".join(sorted(str(p)))
            if x==k:
                return True
        
        return False

        
