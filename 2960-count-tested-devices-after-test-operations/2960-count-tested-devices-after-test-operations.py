class Solution:
    def countTestedDevices(self, batteryPercentages: List[int]) -> int:
        c=0
        n=batteryPercentages
        for i in range(len(n)):
            if n[i]>0:
                c+=1
                for j in range(i+1,len(n)):
                    n[j]-=1
        
        return c
        