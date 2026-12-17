class Solution:
    def sumCounts(self, nums: List[int]) -> int:
        s=0
        for i in range(len(nums)):
            x=set()
            for j in range(i,len(nums)):
                x.add(nums[j])
                s+=len(x)**2
        return s