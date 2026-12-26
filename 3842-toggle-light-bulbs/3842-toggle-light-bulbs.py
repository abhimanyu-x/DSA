from collections import Counter
class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        mp=Counter(bulbs)
        k=[]
        for i in mp:
            if mp[i]%2!=0:
                k.append(i)
        
        k.sort()
        return k