from collections import Counter
class Solution:
    def relativeSortArray(self, arr1: list[int], arr2: list[int]) -> list[int]:
        mp=Counter(arr1)
        k=[]
        for i in arr2:
            k.extend([i]*mp[i])
        
        x=[i for i in arr1 if i not in arr2]
        return k+sorted(x)