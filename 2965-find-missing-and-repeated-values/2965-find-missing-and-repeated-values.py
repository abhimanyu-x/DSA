class Solution:
    def findMissingAndRepeatedValues(self, grid: List[List[int]]) -> List[int]:
        k=[]
        for i in grid:
            k.extend(i)
        
        miss=0
        rep=0
        for i in range(1,len(k)+1):
            if i not in k:
                miss=i
            if k.count(i)>1:
                rep=i
        
        return [rep,miss]