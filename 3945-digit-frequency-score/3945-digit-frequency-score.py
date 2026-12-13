class Solution:
    def digitFrequencyScore(self, n: int) -> int:
        mp={}
        no=list(map(int,str(n)))
        for i in no:
            if i not in mp:
                mp[i]=1
            else:
                mp[i]+=1
        
        s=0
        for i in mp:
            s+=mp[i]*i
        
        return s