class Solution:
    def numEquivDominoPairs(self, dominoes: list[list[int]]) -> int:
        k=[]
        for i in dominoes:
            k.append(tuple(sorted(i)))
        
        mp={}
        for i in k:
            if i not in mp:
                mp[i]=1
            else:
                mp[i]+=1
        
        c=0
        for i in mp:
            if mp[i]>1:
                c+=(mp[i]*(mp[i]-1))//2
        
        return c