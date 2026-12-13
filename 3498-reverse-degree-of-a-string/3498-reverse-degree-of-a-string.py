class Solution:
    def reverseDegree(self, s: str) -> int:
        mp={}
        alphas="abcdefghijklmnopqrstuvwxyz"
        c=26
        for i in alphas:
            mp[i]=c
            c-=1
        
        summ=0
        for i in range(len(s)):
            summ+=mp[s[i]]*(i+1)
        
        return summ