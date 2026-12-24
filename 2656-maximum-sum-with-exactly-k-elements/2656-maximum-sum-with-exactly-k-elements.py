class Solution:
    def maximizeSum(self, nums: List[int], k: int) -> int:
        nums.sort()
        s=nums[-1]
        for i in range(1,k):
            s+=nums[-1]+i
        
        return s