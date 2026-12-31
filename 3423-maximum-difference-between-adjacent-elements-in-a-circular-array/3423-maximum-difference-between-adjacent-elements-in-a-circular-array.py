class Solution:
    def maxAdjacentDistance(self, nums: List[int]) -> int:
        nums.append(nums[0])
        m=0
        for i in range(len(nums)-1):
            m=max(abs(nums[i+1]-nums[i]),m)
        
        return m
