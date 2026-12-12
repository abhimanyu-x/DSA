from statistics import mean 
class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        l=0
        r=k
        csum=sum(nums[:k])
        maxsum=csum
        for i in range(len(nums)-k):
            csum=csum-nums[l]+nums[r]
            maxsum=max(csum,maxsum)
            l+=1
            r+=1
        
        return maxsum/k