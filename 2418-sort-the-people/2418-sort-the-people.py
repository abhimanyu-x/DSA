class Solution:
    def sortPeople(self, names: list[str], heights: list[int]) -> list[str]:
        mp={}
        for i in range(len(names)):
            mp[heights[i]]=names[i]
        
        mp=dict(sorted(mp.items(),reverse=True))
        k=list(mp.values())
        return k