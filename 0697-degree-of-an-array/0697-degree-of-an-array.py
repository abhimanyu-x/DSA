class Solution:
    def findShortestSubArray(self, nums: list[int]) -> int:
        mp={}
        for i in nums:
            if i not in mp:
                mp[i]=1
            else:
                mp[i]+=1
        
        deg=max(mp.values())
        ans=len(nums)
        for i in mp:
            if mp[i]==deg:
                a=nums.index(i)
                b=len(nums)-1-nums[::-1].index(i)
                ans=min(ans,b-a+1)
        
        return ans