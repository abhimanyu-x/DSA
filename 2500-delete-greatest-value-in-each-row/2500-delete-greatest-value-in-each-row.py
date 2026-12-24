class Solution:
    def deleteGreatestValue(self, grid: list[list[int]]) -> int:
        s=0
        while grid[0]:
            k=[]
            for i in grid:
                i.sort()
                k.append(i.pop())      
            s+=max(k)
        
        return s
