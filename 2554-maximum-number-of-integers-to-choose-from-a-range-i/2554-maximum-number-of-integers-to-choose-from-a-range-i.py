class Solution:
    def maxCount(self, banned: list[int], n: int, maxSum: int) -> int:
        x=set(banned)
        s=0
        c=0
        for i in range(1,n+1):
            if i not in x and s+i<=maxSum:
                s+=i
                c+=1
        
        return c
                