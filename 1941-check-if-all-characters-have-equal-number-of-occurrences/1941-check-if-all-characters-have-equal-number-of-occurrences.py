class Solution:
    def areOccurrencesEqual(self, s: str) -> bool:
        mp={}
        for i in s:
            if i not in mp:
                mp[i]=1
            else:
                mp[i]+=1
        
        if len(set(list(mp.values())))==1:
            return True
        return False