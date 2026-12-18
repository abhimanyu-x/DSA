class Solution:
    def finalPrices(self, prices: list[int]) -> list[int]:
        k=[]
        for i in range(len(prices)):
            fl=0
            for j in range(i+1,len(prices)):
                if prices[i]>=prices[j]:
                    k.append(prices[i]-prices[j])
                    fl=1
                    break
            if fl==0:
                k.append(prices[i])
        
        return k