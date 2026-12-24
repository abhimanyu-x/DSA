class Solution:
    def smallestNumber(self, n: int) -> int:
        fl=1
        while fl:
            k=bin(n)[2::]
            if set(k)=={"1"}:
                return n
                fl=0
            else:
                n+=1
