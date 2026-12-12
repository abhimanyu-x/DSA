class Solution:
    def uncommonFromSentences(self, s1: str, s2: str) -> list[str]:
        a=s1.split()
        b=s2.split()
        c=a+b
        mp={}
        for i in c:
            if i not in mp:
                mp[i]=1
            else:
                mp[i]+=1
        
        k=[]
        for i in mp:
            if mp[i]==1:
                k.append(i)
        
        return k