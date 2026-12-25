class Solution:
    def makeSmallestPalindrome(self, s: str) -> str:
        k=list(s)
        n=len(s)
        for i in range(n//2):
           if s[i]!=s[n-i-1]:
            x=min(s[i],s[n-i-1])
            k[i]=x
            k[n-i-1]=x
        
        return "".join(k)
