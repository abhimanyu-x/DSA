from collections import Counter
class Solution:
    def findDuplicates(self, nums: list[int]) -> list[int]:
        mp=Counter(nums)
        k=[]
        for i in mp:
            if mp[i]==2:
                k.append(i)
        
        return k