class Solution:
    def maxCoins(self, piles: list[int]) -> int:
        piles.sort()
        s=0
        n=len(piles)//3

        for i in range(3*n-2,n-1,-2):
            s+=piles[i]
        
        return s