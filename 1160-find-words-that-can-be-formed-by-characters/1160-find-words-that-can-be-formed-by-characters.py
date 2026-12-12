class Solution:
    def countCharacters(self, words: list[str], chars: str) -> int:
        mp={}
        for i in chars:
            if i not in mp:
                mp[i]=1
            else:
                mp[i]+=1
        
        s=0
        for i in words:
            c=0
            temp=mp.copy()
            for j in i:
                if j in temp and temp[j]>0:
                    temp[j]-=1
                    c+=1
                else:
                    break
            if c==len(i):
                s+=len(i)
        
        return s