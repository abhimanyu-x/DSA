class Solution:
    def waysToSplitArray(self, nums: list[int]) -> int:
        total=sum(nums)
        l=0
        r=0
        c=0
        for i in range(len(nums)-1):
            l+=nums[i]
            r=total-l
            if l>=r:
                c+=1
        
        return c