class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        s=0
        for i in range(len(nums)):
            mn=nums[i]
            mx=nums[i]
            for j in range(i,len(nums)):
                mn=min(mn,nums[j])
                mx=max(mx,nums[j])
                s+=mx-mn

        return s