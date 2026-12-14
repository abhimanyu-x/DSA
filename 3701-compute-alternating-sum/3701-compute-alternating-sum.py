class Solution:
    def alternatingSum(self, nums: List[int]) -> int:
        s=0
        c=1
        for i in range(len(nums)):
            s+=nums[i]*c
            c=c*(-1)
        
        return s