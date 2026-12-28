class Solution:
    def maxBottlesDrunk(self, numBottles: int, numExchange: int) -> int:
        eb=numBottles
        c=numBottles
        fb=0
        k=numExchange
        while fb==1 or eb>=numExchange:
            if eb>=numExchange and fb==0:
                fb=1
                eb-=numExchange
                numExchange+=1
            elif fb==1:
                eb+=1
                fb=0
        
        return c+(numExchange-k)