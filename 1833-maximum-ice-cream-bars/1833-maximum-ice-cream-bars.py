class Solution:
    def maxIceCream(self, costs: list[int], coins: int) -> int:
        costs.sort()
        s=0
        c=0
        for i in range(len(costs)):
            if s+costs[i]<=coins:
                c+=1
                s+=costs[i]
            else:
                break
        
        return c
            