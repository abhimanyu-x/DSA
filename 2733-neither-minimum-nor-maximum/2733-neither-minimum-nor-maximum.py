class Solution:
    def findNonMinOrMax(self, nums: List[int]) -> int:
        if len(nums)<3:
            return -1
        a=max(nums)
        nums.remove(a)
        b=min(nums)
        nums.remove(b)
        return nums[0]