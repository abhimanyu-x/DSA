class Solution:
    def firstStableIndex(self, nums: list[int], k: int) -> int:
        n=len(nums)
        for i in range(n):
            x=max(nums[0:i+1])
            y=min(nums[i::])
            if x-y<=k:
                return i
        
        return -1
