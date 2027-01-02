class Solution:
    def getLucky(self, s: str, k: int) -> int:
        mp={chr(i):i-96 for i in range(97,123)}
        n=""
        for i in s:
            n+=str(mp[i])
        
        n=int(n)
        while k>0:
            a=0
            while n!=0:
                d=n%10
                a+=d
                n=n//10
            n=a
            k-=1
        
        return n