class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        k=[]
        for i in edges:
            k.extend(i)
        
        mp={}
        for i in k:
            if i not in mp:
                mp[i]=1
            else:
                mp[i]+=1
        
        return max(mp,key=mp.get)
        