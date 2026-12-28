class Solution:
    def wateringPlants(self, plants: list[int], capacity: int) -> int:
        s=0
        c=capacity
        n=len(plants)
        i=0
        while i<n:
            if c<plants[i]:
                s+=2*i+1
                c=capacity
            else:
                s+=1
            c-=plants[i]
            i+=1
        
        return s