from collections import Counter
class Solution:
    def findingUsersActiveMinutes(self, logs: list[list[int]], k: int) -> list[int]:
        mp={}
        x=[0]*k
        for i in logs:
            if i[0] not in mp:
                mp[i[0]]=set()
            mp[i[0]].add(i[1])
        
        f=[]
        for i in mp:
            f.append(len(mp[i]))
        
        m=Counter(f)
        for i in m:
            x[i-1]=m[i]
        
        return x