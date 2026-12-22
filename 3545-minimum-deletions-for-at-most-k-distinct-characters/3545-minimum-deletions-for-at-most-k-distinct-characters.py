class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        mp={}
        for i in s:
            if i not in mp:
                mp[i]=1
            else:
                mp[i]+=1
        
        x=list(mp.values())
        x.sort()
        a=x.copy()
        c=0
        for i in x:
            if len(a)<=k:
                return c
            else:
                a.remove(i)
                c+=i
        
        return c