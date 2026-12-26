class Solution:
    def minChanges(self, s: str) -> int:
        n=len(s)//2
        c=0
        j=0
        for i in range(1,n+1):
           x=s[j:2*i]
           if x[0]!=x[1]:
            c+=1
           j+=2
        
        return c

