class Solution:
    def stableMountains(self, height: List[int], threshold: int) -> List[int]:
        k=[]
        for i in range(1,len(height)):
            if height[i-1]>threshold:
                k.append(i)
        
        return k