class Solution:
    def minMoves(self, nums: List[int]) -> int:
        k=max(nums)
        s=0
        for i in nums:
            s+=k-i
        
        return s