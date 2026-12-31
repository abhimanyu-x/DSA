from collections import Counter
class Solution:
    def minimumIndex(self, nums: List[int]) -> int:
        mp=Counter(nums)
        n=len(nums)
        x=max(mp,key=mp.get)
        t=mp[x]
        l=0
        for i in range(n-1):
            if nums[i]==x:
                l+=1
            r=t-l
            if l>(i+1)//2 and r>(n-i-1)//2:
                return i
        
        return -1